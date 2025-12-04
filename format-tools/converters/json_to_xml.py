import json
import xmltodict

def json_to_xml(input_file, output_file):
    with open(input_file, 'r') as f:
        data = json.load(f)

    xml_output = xmltodict.unparse({"devices": data}, pretty=True)

    with open(output_file, 'w') as f:
        f.write(xml_output)

    print(f"Converted JSON → XML: {output_file}")


if __name__ == "__main__":
    json_to_xml("samples/devices.json", "output.xml")

