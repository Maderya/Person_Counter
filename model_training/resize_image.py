# utility tool for resizing image

import cv2
import glob
import os

# --- Configuration ---
IMAGE_DIR = "./dataset/original/"
NEW_SIZE = (640, 480)
FILE_PATTERN = 'images_*.jpg'

def resize_images(input_dir, pattern, new_size):

    search_path = os.path.join(input_dir, pattern)

    image_paths = glob.glob(search_path)

    if not image_paths:
        print(
            f"⚠️ No images found matching pattern '{pattern}' in '{input_dir}'")
        return

    print(f"Found {len(image_paths)} images to process...")

    for file_path in image_paths:
        file_name = os.path.basename(file_path)

        # A. Read the image
        img = cv2.imread(file_path)

        if img is None:
            print(f"Could not read image: {file_name}")
            continue

        resized_img = cv2.resize(img, new_size, interpolation=cv2.INTER_AREA)

        success = cv2.imwrite(file_path, resized_img)

        if success:
            print(f"Resized and overwrote: {file_name} to {new_size}")
        else:
            print(f"Failed to write image: {file_name}")

    print("--- Processing complete ---")


if __name__ == "__main__":
    if not os.path.exists(IMAGE_DIR):
        os.makedirs(IMAGE_DIR)
        print(
            f"Created directory: {IMAGE_DIR}. Please place your images here and re-run.")
    else:
        resize_images(IMAGE_DIR, FILE_PATTERN, NEW_SIZE)
