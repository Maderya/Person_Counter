import cv2
import numpy as np
from playwright.sync_api import sync_playwright
from ultralytics import YOLO
import time


def captureVideoFromURL(url: str, OUTPUT_WIDTH=640, OUTPUT_HEIGHT=480):
    BROWSER_CHANNEL = "chrome"  # "chrome" or "chromium"

    with sync_playwright() as p:
        print(f"Launching browser using channel: {BROWSER_CHANNEL}...")
        browser = p.chromium.launch(
            headless=True,
            channel=BROWSER_CHANNEL,
            args=["--start-maximized"]
        )
        context = browser.new_context(
            viewport={"width": OUTPUT_WIDTH, "height": OUTPUT_HEIGHT},
            no_viewport=True
        )
        page = context.new_page()
        page.goto(url)
        page.wait_for_selector('.ytp-play-button', state='visible')

        # Click the play button
        print("Clicking play button...")
        page.locator('.ytp-play-button').click()

        page.wait_for_timeout(2000)

        # enter fullscreen the fullscreen button
        page.locator('.ytp-fullscreen-button').click()

        # Wait for the fullscreen transition to complete
        page.wait_for_timeout(2000)  # Give it 2 seconds to enter fullscreen

        try:
            # Take a screenshot of the *entire page/viewport*
            screenshot_bytes = page.screenshot(type='jpeg', quality=100)

            # Decode bytes to an image array
            np_array = np.frombuffer(screenshot_bytes, np.uint8)

            # Convert from raw bytes to BGR image
            BGR_Frame = cv2.imdecode(np_array, cv2.IMREAD_COLOR)

            if BGR_Frame is not None:
                return BGR_Frame

        except Exception as e:
            print(f"An error occurred during frame capture: {e}")
        finally:
            print("Stopping frame capture and closing browser.")
            context.close()
            browser.close()
            cv2.destroyAllWindows()  # Close any OpenCV display windows


def detectAndTrack(VIDEO_URL: str, MODEL_PATH: str):

    # --- Load Model ---
    YOLO_Model = YOLO(model=MODEL_PATH)
    YOLO_Model.to("cuda")

    if YOLO_Model is not None:
        # get frame
        BGR_Image = captureVideoFromURL(VIDEO_URL)
        masked_image = BGR_Image
        detected_image = BGR_Image

        # create empty frame for polygon mask
        height, width = BGR_Image.shape[:2]
        polygon_mask = np.zeros((height, width, 3), np.uint8)*255

        # create polygon
        polygon_pts = np.array([[0, 0], [128, 0], [128, 128], [0, 128]])

        # draw polygon mask
        cv2.fillPoly(polygon_mask, pts=[polygon_pts],
                     color=(0, 255, 0), lineType=1)
        cv2.addWeighted(BGR_Image, 0.8, polygon_mask, 0.6, 0.0, masked_image)

        return masked_image

    #     # pre-process
    #     RGB_image = cv2.cvtColor(BGR_Image, cv2.COLOR_BGR2RGB)
    #     resized_image = cv2.resize(RGB_image, dsize=(640, 640))

    #     # do detection on all parts of image
    #     detection_result = YOLO_Model.predict(resized_image)

    #     # get detection bbox
    #     for result in detection_result:
    #         detection_bboxes = result.boxes

    #     for bbox in detection_bboxes:
    #         x1, y1, x2, y2 = map(int, bbox.xyxy[0])
    #         midX, midY = (int(x1+x2)/2), (int(y1+y2)/2)
    #         cv2.rectangle(detected_image, (x1, y1), (x2, y2), (255, 0, 0), 1)
    #         cv2.circle(detected_image, (midX, midY), 2, (0, 0, 255), -1)
    # else:
        print("Failed to Load Model. Make sure the path is correct !!!")


if __name__ == "__main__":
    VIDEO_URL = "https://www.youtube.com/watch?v=nZUzP9_jNKI"
    MODEL_PATH = "D:\project\Synapsis_Challenges\model_training\yolo11n.pt"
    video_duration = 15

    start_time = time.time()

    while (time.time() - start_time) < video_duration:
        result = detectAndTrack(VIDEO_URL, MODEL_PATH)
        cv2.imshow("Result", result)
