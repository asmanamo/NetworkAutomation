import json

def json_to_dict(input_file):
    with open(input_file, 'r') as f:
        return json.load(f)

if __name__ == "__main__":
    data = json_to_dict("samples/devices.json")
    print(data)

