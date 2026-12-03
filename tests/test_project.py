import csv
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import patch
import zipfile
import pandas as pd
import yaml

from ece import extractor as ex, comparator as co, executor as run
from ece.schema import validate_kdes
from ece.cli import main


def kde(name="container user", requirement="Ensure that a user for the container has been created."):
    return {"element1": {"name": name, "requirements": [requirement]}}


class ProjectTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def write(self, name, content):
        path = self.root / name
        path.write_text(content, encoding="utf-8")
        return path

    def test_validate_documents_rejects_non_pdf(self):
        # Patch only the PDF dependency; input validation still executes.
        import sys
        from types import SimpleNamespace
        with patch.dict(sys.modules, {"pypdf": SimpleNamespace(PdfReader=None)}):
            with self.assertRaises(ValueError):
                ex.validate_documents(self.write("a.txt", "text"), "missing.pdf")

    def test_zero_shot_prompt(self):
        prompt = ex.zero_shot_prompt("Use USER.")
        self.assertIn("SOURCE EXCERPT:\nUse USER.", prompt)
        self.assertNotIn("Example 1", prompt)

    def test_few_shot_prompt(self):
        prompt = ex.few_shot_prompt("Use USER.")
        self.assertIn("Example 1 output:", prompt)
        self.assertIn("Example 2 output:", prompt)
        self.assertTrue(prompt.endswith("Use USER."))

    def test_chain_of_thought_prompt(self):
        prompt = ex.chain_of_thought_prompt("Use USER.")
        self.assertIn("verify", prompt)
        self.assertIn("Return only the final JSON object", prompt)
        self.assertTrue(prompt.endswith("Use USER."))

    def test_extract_uses_three_prompts_and_reuses_identical_input(self):
        requirement = kde()["element1"]["requirements"][0]
        doc = ex.Document(Path("same.pdf"), "abc", requirement)
        calls = []
        def generate(prompt):
            calls.append(prompt)
            return json.dumps(kde())
        paths = ex.extract_kdes((doc, doc), self.root, generate)
        self.assertEqual(len(calls), 3)
        self.assertNotEqual(paths[0], paths[1])
        self.assertEqual(paths[0].read_bytes(), paths[1].read_bytes())
        self.assertEqual(yaml.safe_load(paths[0].read_text()), kde())
        self.assertIn("## few-shot", (self.root / "PROMPT.md").read_text())

    def test_collect_llm_outputs(self):
        path = ex.collect_llm_outputs([{"model": ex.MODEL_ID, "prompt": "p",
                                      "type": "zero-shot", "output": "{}"}],
                                     self.root / "log.txt")
        content = path.read_text()
        for heading in ("LLM Name", "Prompt Used", "Prompt Type", "LLM Output"):
            self.assertIn(f"*{heading}*", content)

    def test_load_yaml_files(self):
        first = self.write("a.yaml", yaml.safe_dump(kde()))
        second = self.write("b.yaml", yaml.safe_dump(kde()))
        self.assertEqual(co.load_yaml_files(first, second), (kde(), kde()))
        first.write_text("element1: 12")
        with self.assertRaises(ValueError):
            co.load_yaml_files(first, second)

    def test_compare_names_detects_both_added_and_removed(self):
        path = co.compare_names(kde("user"), kde("health"), self.root / "names.txt")
        self.assertEqual(path.read_text().splitlines(), ["health", "user"])
        co.compare_names(kde(), kde(), path)
        self.assertEqual(path.read_text().strip(), co.NO_NAMES)

    def test_compare_requirements_preserves_commas(self):
        path = co.compare_requirements(kde("user", "Use user, not root"), kde("user", "Use guest"),
                                       self.root / "requirements.txt")
        rows = list(csv.reader(io.StringIO(path.read_text())))
        self.assertEqual(rows, [["user", "Use guest"], ["user", "Use user, not root"]])
        co.compare_requirements(kde(), kde(), path)
        self.assertEqual(path.read_text().strip(), co.NO_REQUIREMENTS)

    def test_load_difference_files(self):
        names = self.write("names.txt", co.NO_NAMES)
        requirements = self.write("requirements.txt", 'user,"Use user, not root"\n')
        self.assertEqual(run.load_difference_files(names, requirements)[0], co.NO_NAMES)
        requirements.write_text("broken")
        with self.assertRaises(ValueError):
            run.load_difference_files(names, requirements)

    def test_map_rules_all_three_outcomes(self):
        path = self.root / "rules.txt"
        run.map_rules((co.NO_NAMES, co.NO_REQUIREMENTS), path)
        self.assertEqual(path.read_text().strip(), run.NO_DIFFERENCES)
        run.map_rules(("host audit", "host audit,Audit the Docker daemon\n"), path)
        self.assertEqual(path.read_text().strip(), run.NO_MAPPING)
        run.map_rules((co.NO_NAMES, "user,Ensure that a user for the container has been created.\n"), path)
        self.assertEqual(path.read_text().strip(), "DL3002")

    def test_host_root_requirement_does_not_map_to_image_user(self):
        path = run.map_rules(("daemon", "daemon,Ensure root ownership of the Docker socket.\n"),
                             self.root / "rules.txt")
        self.assertEqual(path.read_text().strip(), run.NO_MAPPING)

    def test_execute_hadolint_aggregates_and_filters(self):
        rules = self.write("rules.txt", "DL3002")
        dockerfile = self.write("Dockerfile", "FROM ubuntu\nUSER root\n")
        findings = [{"code": "DL3002", "level": "warning", "message": "root"}] * 2
        findings += [{"code": "DL3006", "level": "warning", "message": "tag"}]
        configurations = []
        def fake_scan(binary, path, config):
            configurations.append(yaml.safe_load(config.read_text()))
            return findings
        with patch.object(run.shutil, "which", return_value="hadolint"), \
                patch.object(run, "_scan", side_effect=fake_scan):
            frame = run.execute_hadolint(rules, dockerfile)
        self.assertEqual(frame.to_dict("records"), [
            {"FilePath": "Dockerfile", "DefaultSeverity": "warning", "RULEID": "DL3002", "COUNT": 2}
        ])
        self.assertEqual(configurations[1]["ignored"], ["DL3006"])

    def test_no_mapping_runs_all_and_empty_csv_has_headers(self):
        rules = self.write("rules.txt", run.NO_MAPPING)
        dockerfile = self.write("Dockerfile", "FROM scratch\n")
        with patch.object(run.shutil, "which", return_value="hadolint"), \
                patch.object(run, "_scan", return_value=[]) as scan:
            frame = run.execute_hadolint(rules, dockerfile)
        self.assertEqual(scan.call_count, 1)
        output = run.write_csv(frame, self.root / "empty.csv")
        self.assertEqual(output.read_text().strip(), ",".join(run.COLUMNS))

    def test_scan_process_failure_is_not_a_clean_result(self):
        result = subprocess.CompletedProcess([], 2, "", "bad option")
        with patch.object(run.subprocess, "run", return_value=result):
            with self.assertRaises(RuntimeError):
                run._scan("hadolint", "Dockerfile", "config.yaml")

    def test_write_csv(self):
        frame = pd.DataFrame([["a/Dockerfile", "warning", "DL3002", 3]], columns=run.COLUMNS)
        output = run.write_csv(frame, self.root / "scan.csv")
        self.assertEqual(pd.read_csv(output).to_dict("records"), frame.to_dict("records"))

    def test_zip_traversal_rejected(self):
        archive = self.root / "dataset.zip"
        with zipfile.ZipFile(archive, "w") as stream:
            stream.writestr("../Dockerfile", "FROM scratch")
        with self.assertRaises(ValueError):
            run._dockerfiles(archive, self.root / "extract")

    def test_empty_requirements_rejected(self):
        with self.assertRaises(ValueError):
            validate_kdes({"element1": {"name": "user", "requirements": []}})

    def test_yaml_cli_pipeline(self):
        first = self.write("a.yaml", yaml.safe_dump(kde()))
        second = self.write("b.yaml", yaml.safe_dump(kde()))
        dockerfile = self.write("Dockerfile", "FROM scratch")
        output = self.root / "result"
        with patch("ece.cli.shutil.which", return_value="hadolint"), \
                patch("ece.cli.execute_hadolint", return_value=pd.DataFrame(columns=run.COLUMNS)):
            status = main([str(first), str(second), str(dockerfile), "--from-yaml", "--output", str(output)])
        self.assertEqual(status, 0)
        self.assertEqual((output / "rules.txt").read_text().strip(), run.NO_DIFFERENCES)
        self.assertEqual(json.loads((output / "run.json").read_text())["mode"], "existing-yaml")

    def test_archive_metadata_excluded_and_sample_limited(self):
        archive = self.root / "dataset.zip"
        with zipfile.ZipFile(archive, "w") as stream:
            stream.writestr("__MACOSX/._a.Dockerfile", "metadata")
            stream.writestr("data/a.Dockerfile", "FROM scratch")
            stream.writestr("data/b.Dockerfile", "FROM scratch")
        root, files = run._dockerfiles(archive, self.root / "extract", max_files=1)
        self.assertEqual([path.relative_to(root).as_posix() for path in files], ["data/a.Dockerfile"])
        self.assertFalse((root / "__MACOSX").exists())

    @unittest.skipUnless(shutil.which("hadolint"), "Hadolint executable is not installed")
    def test_real_hadolint(self):
        dockerfile = self.write("Dockerfile", "FROM ubuntu:22.04\nUSER root\n")
        rules = self.write("rules.txt", "DL3002")
        result = run.execute_hadolint(rules, dockerfile)
        self.assertEqual(set(result["RULEID"]), {"DL3002"})
        self.assertEqual(int(result["COUNT"].sum()), 1)


if __name__ == "__main__":
    unittest.main()