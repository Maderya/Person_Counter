import cv2
import numpy as np
from ultralytics import YOLO


TrackStatusDict = {}
count_inside = 0
count_outside = 0


def detectAndTrack(BGR_Image, MODEL, TRACKER_PATH):
    global TrackStatusDict, count_inside, count_outside

    class_list = [
        'person', 'bicycle', 'car', 'motorcycle', 'airplane', 'bus',
        'train', 'truck', 'boat', 'traffic light', 'fire hydrant', 'stop sign',
        'parking meter', 'bench', 'bird', 'cat', 'dog', 'horse', 'sheep',
        'cow', 'elephant', 'bear', 'zebra', 'giraffe', 'backpack', 'umbrella',
        'handbag', 'tie', 'suitcase', 'frisbee', 'skis', 'snowboard',
        'sports ball', 'kite', 'baseball bat', 'baseball glove', 'skateboard',
        'surfboard', 'tennis racket', 'bottle', 'wine glass', 'cup', 'fork',
        'knife', 'spoon', 'bowl', 'banana', 'apple', 'sandwich', 'orange',
        'broccoli', 'carrot', 'hot dog', 'pizza', 'donut', 'cake', 'chair',
        'couch', 'potted plant', 'bed', 'dining table', 'toilet', 'tv',
        'laptop', 'mouse', 'remote', 'keyboard', 'cell phone', 'microwave',
        'oven', 'toaster', 'sink', 'refrigerator', 'book', 'clock', 'vase',
        'scissors', 'teddy bear', 'hair drier', 'toothbrush'
    ]

    # get frame
    masked_image = BGR_Image
    detected_image = BGR_Image
    BGR_Image_copy = BGR_Image

    # create empty frame for polygon mask
    height, width = BGR_Image.shape[:2]
    polygon_mask = np.zeros((height, width, 3), np.uint8)*255

    # create polygon
    # polygon_pts = np.array([[630, 101], [340, 477], [640, 480], [640, 101]])
    polygon_pts = np.array([[340, 100], [340, 480], [640, 480], [640, 100]])

    # draw polygon mask
    cv2.fillPoly(polygon_mask, pts=[polygon_pts],
                 color=(0, 128, 0), lineType=1)
    cv2.addWeighted(BGR_Image_copy, 0.8, polygon_mask, 0.3, 0.0, masked_image)

    # do detection on all parts of image
    detection_result = MODEL.track(
        BGR_Image, imgsz=640, half=True, tracker=TRACKER_PATH)

    # get detection bbox
    for result in detection_result:
        # result.boxes is the Boxes object, which contains all detection info
        boxes = result.boxes

    for box in boxes:
        # Bounding Box Coordinates
        x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
        bbox = [x1, y1, x2-x1, y2-y1]

        # Confidence Score
        confidence = box.conf[0].item()

        # Class ID
        class_id = int(box.cls[0].item())

        # Class Name
        class_name = class_list[class_id]

        # get object track id
        TrackId = int(box.id[0].item())

        # draw bbox
        cv2.rectangle(detected_image, (x1, y1), (x2, y2), (255, 0, 0), 3)

        # draw circle at center bbox
        MidX = int((x1+x2)/2)
        MidY = int((y1+y2)/2)
        centroid = (MidX, MidY)
        cv2.circle(detected_image, centroid, 2, (0, 0, 255), 2)

        # add detected info to list
        # DetectedList.append((bbox, confidence, class_name))

        # count only person (human)
        if class_name == "person":
            # check object position
            is_inside_roi = cv2.pointPolygonTest(polygon_pts, centroid, False)

            # current_state = "inside" if is_inside_roi else "outside"
            if is_inside_roi == 1.0:
                current_state = "inside"
            else:
                current_state = "outside"

            # Check if the track ID is brand new (not in the state dictionary)
            is_new_track = TrackId not in TrackStatusDict

            # Get prev state
            prev_state = TrackStatusDict.get(TrackId, "outside")

            # --- Transition Logic ---
            if current_state != prev_state:
                if current_state == "inside":
                    count_inside += 1
                    count_outside = max(0, count_outside-1)

                elif current_state == "outside":
                    count_outside += 1
                    count_inside = max(0, count_inside-1)

            # === FIX: Handle new tracks appearing outside the ROI ===
            elif is_new_track and current_state == "outside":
                # This is a new track that appeared outside the ROI (OUT -> OUT transition)
                # It needs to be counted initially.
                count_outside += 1

            TrackStatusDict[TrackId] = current_state
            # Draw Label
            full_label = class_name + " " + "id: " + \
                str(TrackId) + " " + str(round(confidence, 2))
            # fill rectangle for text
            cv2.rectangle(masked_image, (x1, y1-10), (x2, y1), (255, 0, 0), -1)
            cv2.putText(masked_image, str(full_label), (x1+3, y1-3),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

            print(f"inside = {count_inside}")
            print(f"outside = {count_outside}")

    label_count_inside = "Inside RoI :" + str(count_inside)
    label_count_outside = "Outside RoI :" + str(count_outside)
    cv2.putText(masked_image, str(label_count_inside), (0, 20),
                cv2.FONT_HERSHEY_COMPLEX, 0.5, (255, 255, 255), 1)

    cv2.putText(masked_image, str(label_count_outside), (400, 20),
                cv2.FONT_HERSHEY_COMPLEX, 0.5, (255, 255, 255), 1)

    return masked_image


if __name__ == "__main__":

    VIDEO_URL = "https://www.youtube.com/watch?v=nZUzP9_jNKI"
    MODEL_PATH = "D:/project/Synapsis_Challenges/model_training/yolo11n.pt"
    VIDEO_PATH = "D:/project/Synapsis_Challenges/app/video_test.mp4"
    # VIDEO_PATH = "D:/project/Synapsis_Challenges/model_training/videos/7c4f506ab1f3e5c0ce2df87f8b09660b.webm"
    TRACKER_PATH = "bytetrack.yaml"

    # --- Load Model ---
    YOLO_Model = YOLO(model=MODEL_PATH)
    YOLO_Model.to("cuda")

    if YOLO_Model is not None:
        cap = cv2.VideoCapture(VIDEO_PATH)
        if not cap.isOpened():
            print("Error: Could not Open Video File")
        else:
            print("Video file opened successfully")

        while True:
            ret, frame = cap.read()
            if not ret:
                print("End of video or error occurred.")
                break

            frame = cv2.resize(frame, (640, 480))
            result = detectAndTrack(
                frame, YOLO_Model, TRACKER_PATH)
            cv2.imshow("Video Frame", result)

            # Wait for 1ms for key press to continue or exit if 'q' is pressed
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    else:
        print("error, failed to load model")
