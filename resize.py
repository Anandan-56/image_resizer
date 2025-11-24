import os
from PIL import Image

# Folders
input_folder = "input_images"
output_folder = "output_images"

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

# Target size (width, height)
new_size = (800, 800)

# Loop through all files in input folder
for file_name in os.listdir(input_folder):
    file_path = os.path.join(input_folder, file_name)

    # Ignore if not a file
    if not os.path.isfile(file_path):
        continue

    try:
        # Open image
        img = Image.open(file_path)

        # Resize image
        img = img.resize(new_size)

        # Change extension to .png (you can change if you want)
        base_name = os.path.splitext(file_name)[0]
        new_file_name = base_name + ".png"

        # Full save path
        save_path = os.path.join(output_folder, new_file_name)

        # Save image
        img.save(save_path)

        print(f"Processed: {file_name} -> {new_file_name}")

    except Exception as e:
        print(f"Skipping {file_name}: {e}")
