import os
import shutil
import random
from pathlib import Path

# Define paths
original_dataset_dir = Path("original_dataset")  # Your full unsplit dataset
base_dir = Path("dataset")  # Where split folders will go
train_dir = base_dir / "train"
val_dir = base_dir / "val"
test_dir = base_dir / "test"

# Create destination folders
for folder in [train_dir, val_dir, test_dir]:
    folder.mkdir(parents=True, exist_ok=True)

# Ratios
train_ratio = 0.8
val_ratio = 0.1
test_ratio = 0.1

# Process each plant class
for class_folder in original_dataset_dir.iterdir():
    if class_folder.is_dir():
        images = list(class_folder.glob("*.*"))
        random.shuffle(images)
        total = len(images)

        # Split indices
        train_end = int(train_ratio * total)
        val_end = train_end + int(val_ratio * total)

        # Split image lists
        train_imgs = images[:train_end]
        val_imgs = images[train_end:val_end]
        test_imgs = images[val_end:]

        # Create class subfolders and copy
        for split_imgs, split_dir in [(train_imgs, train_dir), (val_imgs, val_dir), (test_imgs, test_dir)]:
            class_target = split_dir / class_folder.name
            class_target.mkdir(parents=True, exist_ok=True)
            for img in split_imgs:
                shutil.copy(img, class_target / img.name)

print("✅ Dataset split into train (80%), val (10%), and test (10%) successfully!")
