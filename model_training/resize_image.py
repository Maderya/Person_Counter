import cv2
import glob
import os

# --- Configuration ---
# Set the directory where your images are located
IMAGE_DIR = "./raw_images/"
# Set the desired new dimensions (width, height)
NEW_SIZE = (640, 480)
# Set the file pattern to match (e.g., 'image_1.jpg', 'image_2.jpg', etc.)
# The ** operator matches any combination of characters and numbers.
FILE_PATTERN = 'images_*.jpg'


def resize_images(input_dir, pattern, new_size):
    """
    Reads images matching a pattern, resizes them, and overwrites 
    them with the new dimensions.
    """
    # 1. Define the search path
    search_path = os.path.join(input_dir, pattern)

    # 2. Use glob to find all files matching the pattern
    image_paths = glob.glob(search_path)

    if not image_paths:
        print(
            f"⚠️ No images found matching pattern '{pattern}' in '{input_dir}'")
        return

    print(f"Found {len(image_paths)} images to process...")

    # 3. Process each image
    for file_path in image_paths:
        # Get just the filename (e.g., 'image_1.jpg') for logging
        file_name = os.path.basename(file_path)

        # A. Read the image
        img = cv2.imread(file_path)

        # Check if the image was loaded successfully (cv2.imread returns None on failure)
        if img is None:
            print(f"Could not read image: {file_name}")
            continue

        # B. Resize the image
        # cv2.resize takes the image and the new (width, height) tuple
        resized_img = cv2.resize(img, new_size, interpolation=cv2.INTER_AREA)
        # INTER_AREA is generally preferred for image shrinking

        # C. Write the resized image back to the *same* path, overwriting the original
        success = cv2.imwrite(file_path, resized_img)

        if success:
            print(f"Resized and overwrote: {file_name} to {new_size}")
        else:
            print(f"Failed to write image: {file_name}")

    print("--- Processing complete ---")


# --- Run the function ---
if __name__ == "__main__":
    # Create the directory if it doesn't exist (you should put your images here)
    if not os.path.exists(IMAGE_DIR):
        os.makedirs(IMAGE_DIR)
        print(
            f"Created directory: {IMAGE_DIR}. Please place your images here and re-run.")
    else:
        resize_images(IMAGE_DIR, FILE_PATTERN, NEW_SIZE)
