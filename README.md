Image Resizer and Converter Script

This project is a simple Python script that automatically resizes images and converts them to PNG format. It is useful when you need to bulk-process images for web apps, machine learning datasets, or optimization tasks.

🚀 Features

Bulk image processing

Resizes all images to 800×800 pixels

Converts any supported format (JPG, JPEG, WEBP, etc.) to PNG

Skips unsupported or corrupted files

Automatically creates the output folder

📁 Project Structure
project/
│── input_images/      # Place your original images here
│── output_images/     # Processed images will be saved here
│── resize.py          # Main Python script
│── README.md

🛠️ Requirements

Make sure you have Python installed, then install Pillow:

pip install pillow

▶️ How to Use

Put your images inside the input_images folder

Run the script:

python resize.py


Your processed PNG images will appear in output_images

🧾 Code Overview

Loops through all files in input_images

Uses Pillow (PIL) to open and resize images

Converts them to .png format

Saves them inside output_images

Prints progress in the terminal

🔧 Customization

You can change the target size inside the script:

new_size = (800, 800)


Or change the output format:

new_file_name = base_name + ".png"


Replace .png with .jpg or others if needed.  
input:
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/68908629-b2a6-49cc-8363-6a125d7c8b01" />


output:
<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/1ee7181f-a53c-423d-b44c-15efaa26122a" />


🙌 Author

Created by S. Anandan
Python Developer | Cyber Security Engineer (in progress)
