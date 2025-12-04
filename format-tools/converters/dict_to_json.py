import json
from samples.devices import devices

def dict_to_json(dict_data, output_file):
    with open(output_file, 'w') as f:
        json.dump(dict_data, f, indent=2)
    print(f"Dict → JSON written to {output_file}")

if __name__ == "__main__":
    dict_to_json(devices, "output.json")

