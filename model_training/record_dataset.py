# Create dataset and save it as video

import cv2
import numpy as np
from playwright.sync_api import sync_playwright
import time
import os

# --- config ---
YOUTUBE_VIDEO_URL = "https://www.youtube.com/watch?v=d3NL7WB4vHU"
FRAME_CAPTURE_DURATION_SECONDS = 60  # video duration
SAVE_PATH = "D:/project/Synapsis_Challenges/model_training/videos"
RECORD_DURATION = 65_000  # in millisec

OUTPUT_WIDTH = 1920
OUTPUT_HEIGHT = 1080
BROWSER_CHANNEL = "chrome"  # "chrome" or "chromium"


def capture_and_save(url: str, savepath: str):
    FULL_OUTPUT_PATH = savepath + "record1.avi"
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
            no_viewport=False,  # Use the full screen of the browser
            record_video_dir=savepath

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

        # record video
        print("Recording ....")
        page.wait_for_timeout(RECORD_DURATION)
        print("Recording Complete")

        context.close()
        browser.close()


# --- Run the function ---
capture_and_save(YOUTUBE_VIDEO_URL, SAVE_PATH)
