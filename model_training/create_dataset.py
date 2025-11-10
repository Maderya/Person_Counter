# take screenshot

import cv2
import numpy as np
from playwright.sync_api import sync_playwright
import time
import os

# --- config ---
YOUTUBE_VIDEO_URL = "https://www.youtube.com/watch?v=d3NL7WB4vHU"
SAVE_PATH = "D:/project/Synapsis_Challenges/model_training/raw_images"

OUTPUT_WIDTH = 1920
OUTPUT_HEIGHT = 1080
BROWSER_CHANNEL = "chrome"  # "chrome" or "chromium"


def capture_and_save(url: str):
    with sync_playwright() as p:
        print(f"Launching browser using channel: {BROWSER_CHANNEL}...")
        # Launch
        browser = p.chromium.launch(
            headless=True,
            channel=BROWSER_CHANNEL,
            args=["--start-maximized"]
        )
        context = browser.new_context(
            viewport={"width": OUTPUT_WIDTH, "height": OUTPUT_HEIGHT},
            no_viewport=True,  # Use the full screen of the browser

        )
        page = context.new_page()

        print(f"Navigating to {url}...")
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

        frame_count = 0
        file_count = 116  # dont forget to adjust this

        try:
            while file_count <= 150:
                frame_count += 1

                # Take a screenshot of the *entire page/viewport*
                screenshot_bytes = page.screenshot(type='jpeg', quality=100)

                # Decode bytes to an image array
                np_array = np.frombuffer(screenshot_bytes, np.uint8)
                # Convert from raw bytes to BGR image
                frame_np = cv2.imdecode(np_array, cv2.IMREAD_COLOR)
                # RGB_frame = cv2.cvtColor(frame_np, cv2.COLOR_BGR2RGB)

                if frame_np is not None:
                    # --- Pass frame to your OpenCV function ---

                    if (frame_count % 5 == 0):
                        file_count += 1
                        file_name = SAVE_PATH + "/images_" + \
                            str(file_count) + ".jpg"
                        isWritten = cv2.imwrite(file_name, img=frame_np)

                    if cv2.waitKey(1) & 0xFF == ord('q'):  # Press 'q' to quit
                        break
                else:
                    print(
                        f"Warning: Could not decode screenshot for frame {frame_count}")

        except Exception as e:
            print(f"An error occurred during frame capture: {e}")
        finally:
            print("Capture Complete")
            context.close()
            browser.close()
            cv2.destroyAllWindows()


# --- Run the function ---
capture_and_save(YOUTUBE_VIDEO_URL)
