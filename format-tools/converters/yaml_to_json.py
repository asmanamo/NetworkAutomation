import json
import yaml

def yaml_to_json(input_file, output_file):
    with open(input_file, 'r') as f:
        data = yaml.safe_load(f)

    with open(output_file, 'w') as f:
        json.dump(data, f, indent=2)

    print(f"Converted YAML → JSON: {output_file}")


if __name__ == "__main__":
    yaml_to_json("samples/devices.yaml", "output.json")

