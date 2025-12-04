import json
import xmltodict

def xml_to_json(input_file, output_file):
    with open(input_file, 'r') as f:
        xml_data = f.read()

    data = xmltodict.parse(xml_data)

    with open(output_file, 'w') as f:
        json.dump(data, f, indent=2)

    print(f"Converted XML → JSON: {output_file}")


if __name__ == "__main__":
    xml_to_json("samples/devices.xml", "output.json")

