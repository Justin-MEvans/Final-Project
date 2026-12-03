import csv
from pathlib import Path
import yaml
from .schema import index_kdes, validate_kdes

NO_NAMES = "NO DIFFERENCES IN REGARDS TO ELEMENT NAMES"
NO_REQUIREMENTS = "NO DIFFERENCES IN REGARDS TO ELEMENT REQUIREMENTS"


def load_yaml_files(first, second):
    result = []
    for filename in (first, second):
        path = Path(filename)
        if not path.is_file() or path.suffix.lower() not in (".yaml", ".yml"):
            raise ValueError(f"Expected a YAML file: {path}")
        if path.stat().st_size > 20 * 1024 * 1024:
            raise ValueError("YAML file exceeds 20 MiB.")
        try:
            result.append(validate_kdes(yaml.safe_load(path.read_text(encoding="utf-8"))))
        except yaml.YAMLError as error:
            raise ValueError(f"Invalid YAML in {path.name}") from error
    return tuple(result)


def compare_names(first, second, destination):
    names = sorted(set(index_kdes(first)) ^ set(index_kdes(second)))
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(names) + "\n" if names else NO_NAMES + "\n",
                    encoding="utf-8")
    return path


def compare_requirements(first, second, destination):
    left, right = index_kdes(first), index_kdes(second)
    rows = [(name, requirement)
            for name in sorted(left.keys() | right.keys())
            for requirement in sorted(left.get(name, set()) ^ right.get(name, set()))]
    path = Path(destination)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as stream:
        if rows:
            csv.writer(stream).writerows(rows)
        else:
            stream.write(NO_REQUIREMENTS + "\n")
    return path