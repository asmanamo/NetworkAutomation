import json
import yaml

def json_to_yaml(input_file, output_file):
    with open(input_file, 'r') as f:
        data = json.load(f)

    with open(output_file, 'w') as f:
        yaml.dump(data, f, sort_keys=False)

    print(f"Converted JSON → YAML: {output_file}")


if __name__ == "__main__":
    json_to_yaml("samples/devices.json", "output.yaml")

