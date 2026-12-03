import unicodedata


def clean(text):
    return " ".join(unicodedata.normalize("NFKC", text).split())


def validate_kdes(data):
    if not isinstance(data, dict):
        raise ValueError("KDE output must be a dictionary.")
    merged = {}
    for key, element in data.items():
        if not isinstance(key, str) or not isinstance(element, dict):
            raise ValueError("Each element must be a named dictionary.")
        name = element.get("name")
        requirements = element.get("requirements")
        if not isinstance(name, str) or not clean(name):
            raise ValueError("Each element needs a nonempty name.")
        if not isinstance(requirements, list) or not requirements:
            raise ValueError("Each element needs a nonempty requirements list.")
        if any(not isinstance(item, str) or not clean(item) for item in requirements):
            raise ValueError("Requirements must be nonempty strings.")
        name = clean(name)
        merged.setdefault(name, set()).update(clean(item) for item in requirements)
    return {
        f"element{i}": {"name": name, "requirements": sorted(merged[name])}
        for i, name in enumerate(sorted(merged), 1)
    }


def index_kdes(data):
    valid = validate_kdes(data)
    return {entry["name"]: set(entry["requirements"]) for entry in valid.values()}