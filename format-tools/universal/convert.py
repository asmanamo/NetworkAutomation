import json
import yaml
import xmltodict
import sys
from pathlib import Path


def detect_format(file):
    ext = Path(file).suffix.lower()
    if ext == ".json": return "json"
    if ext in [".yaml", ".yml"]: return "yaml"
    if ext == ".xml": return "xml"
    if ext == ".py": return "python"
    raise ValueError("Unsupported format.")


def load_data(file, fmt):
    if fmt == "json":
        return json.load(open(file))
    if fmt == "yaml":
        return yaml.safe_load(open(file))
    if fmt == "xml":
        return xmltodict.parse(open(file).read())
    if fmt == "python":
        namespace = {}
        exec(open(file).read(), namespace)
        return namespace.get("devices")
    raise ValueError("Unsupported format.")


def save_data(data, file):
    ext = Path(file).suffix.lower()
    if ext == ".json":
        json.dump(data, open(file, 'w'), indent=2)
    elif ext in [".yaml", ".yml"]:
        yaml.dump(data, open(file, 'w'), sort_keys=False)
    elif ext == ".xml":
        xml = xmltodict.unparse({"root": data}, pretty=True)
        open(file, 'w').write(xml)
    else:
        raise ValueError("Unsupported output format.")
    print(f"Converted → {file}")


if __name__ == "__main__":
    input_file, output_file = sys.argv[1], sys.argv[2]
    fmt = detect_format(input_file)
    data = load_data(input_file, fmt)
    save_data(data, output_file)

