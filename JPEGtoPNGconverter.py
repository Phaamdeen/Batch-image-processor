import sys
import os
from PIL import Image

INPUT_FOLDER = './pics_poka'
OUTPUT_FOLDER = 'converted_pngs_resized' # Renamed output folder for clarity
TARGET_WIDTH = 800 # Set a target width in pixels (e.g., 800px wide)

if not os.path.exists(OUTPUT_FOLDER):
    os.makedirs(OUTPUT_FOLDER)
    print(f"Created directory: {OUTPUT_FOLDER}")
else:
    print(f"Directory already exists: {OUTPUT_FOLDER}")

print(f"\nStarting batch conversion, resizing to {TARGET_WIDTH}px width, and optimization...")

for filename in os.listdir(INPUT_FOLDER):
    input_path = os.path.join(INPUT_FOLDER, filename)

    if os.path.isfile(input_path) and filename.lower().endswith(('.jpg', '.jpeg')):
        try:
            with Image.open(input_path) as img:
                name_without_ext = os.path.splitext(filename)[0]
                output_path = os.path.join(OUTPUT_FOLDER, f"{name_without_ext}.png")

                # Calculate new height while maintaining aspect ratio
                width_percent = (TARGET_WIDTH / float(img.size[0]))
                new_height = int((float(img.size[1]) * float(width_percent)))
                new_size = (TARGET_WIDTH, new_height)

                # Resize the image using a quality filter
                resized_img = img.resize(new_size, Image.Resampling.LANCZOS)

                # Save the resized image with optimization ON
                resized_img.save(output_path, 'png', optimize=True)

                print(f"Resized and Converted: {filename} to {new_size} -> {os.path.basename(output_path)}")

        except Exception as e:
            print(f"Error converting file {filename}: {e}")
    else:
        if os.path.isfile(input_path):
             print(f"Skipping non-JPEG file: {filename}")

print("\nBatch conversion complete.")

