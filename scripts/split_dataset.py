import os
import shutil
import random

BASE_DIR = r"C:\Antigravity Projects\SmartVehicleVerification\dataset"

IMAGES_DIR = os.path.join(BASE_DIR, "images")
LABELS_DIR = os.path.join(BASE_DIR, "labels")

TRAIN_IMAGES = os.path.join(BASE_DIR, "train", "images")
TRAIN_LABELS = os.path.join(BASE_DIR, "train", "labels")

VAL_IMAGES = os.path.join(BASE_DIR, "valid", "images")
VAL_LABELS = os.path.join(BASE_DIR, "valid", "labels")

for path in [
    TRAIN_IMAGES,
    TRAIN_LABELS,
    VAL_IMAGES,
    VAL_LABELS
]:
    os.makedirs(path, exist_ok=True)

images = [
    f for f in os.listdir(IMAGES_DIR)
    if f.lower().endswith((".jpg", ".jpeg", ".png"))
]

random.shuffle(images)

split_index = int(len(images) * 0.8)

train_images = images[:split_index]
val_images = images[split_index:]

def copy_files(image_list, img_dest, lbl_dest):

    copied = 0

    for img in image_list:

        img_src = os.path.join(IMAGES_DIR, img)

        xml_name = os.path.splitext(img)[0] + ".txt"
        label_src = os.path.join(LABELS_DIR, xml_name)

        if os.path.exists(label_src):

            shutil.copy2(img_src, img_dest)
            shutil.copy2(label_src, lbl_dest)

            copied += 1

    return copied

train_count = copy_files(
    train_images,
    TRAIN_IMAGES,
    TRAIN_LABELS
)

val_count = copy_files(
    val_images,
    VAL_IMAGES,
    VAL_LABELS
)

print(f"Train: {train_count}")
print(f"Validation: {val_count}")