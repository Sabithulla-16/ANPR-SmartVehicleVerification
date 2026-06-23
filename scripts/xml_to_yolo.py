import os
import xml.etree.ElementTree as ET

XML_DIR = r"C:\Antigravity Projects\SmartVehicleVerification\dataset\annotations"
LABEL_DIR = r"C:\Antigravity Projects\SmartVehicleVerification\dataset\labels"

os.makedirs(LABEL_DIR, exist_ok=True)

count = 0

for xml_file in os.listdir(XML_DIR):

    if not xml_file.endswith(".xml"):
        continue

    tree = ET.parse(
        os.path.join(XML_DIR, xml_file)
    )

    root = tree.getroot()

    size = root.find("size")

    width = int(size.find("width").text)
    height = int(size.find("height").text)

    yolo_lines = []

    for obj in root.findall("object"):

        box = obj.find("bndbox")

        xmin = float(box.find("xmin").text)
        ymin = float(box.find("ymin").text)
        xmax = float(box.find("xmax").text)
        ymax = float(box.find("ymax").text)

        x_center = ((xmin + xmax) / 2) / width
        y_center = ((ymin + ymax) / 2) / height

        box_width = (xmax - xmin) / width
        box_height = (ymax - ymin) / height

        yolo_lines.append(
            f"0 {x_center} {y_center} {box_width} {box_height}"
        )

    txt_file = xml_file.replace(".xml", ".txt")

    with open(
        os.path.join(LABEL_DIR, txt_file),
        "w"
    ) as f:
        f.write("\n".join(yolo_lines))

    count += 1

print(f"Converted {count} XML files")