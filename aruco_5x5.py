import cv2
import os

input_folder = "/home/vighneshreddy/Images"   # Replace with your input folder path
output_folder = "/home/vighneshreddy/rotated_images" # Replace with your output folder path

# Create output folder if it doesn't exist
os.makedirs(output_folder, exist_ok=True)

for filename in os.listdir(input_folder):
    if filename.lower().endswith((".png", ".jpg", ".jpeg", ".bmp")):
        img_path = os.path.join(input_folder, filename)
        img = cv2.imread(img_path)

        if img is None:
            print(f"Failed to load {filename}")
            continue

        rotated_img = cv2.rotate(img, cv2.ROTATE_180)

        output_path = os.path.join(output_folder, filename)
        cv2.imwrite(output_path, rotated_img)
        print(f"Rotated and saved: {filename}")

