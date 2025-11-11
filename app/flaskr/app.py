from flask import Flask, render_template, Response, g, jsonify
import cv2
from ultralytics import YOLO
import numpy as np
import sqlite3
import time
from db import init_app, get_db, DATABASE

# init webapp
app = Flask(__name__)
init_app(app=app)

# Object Detect and Track Function
TrackStatusDict = {}
count_inside = 0
count_outside = 0


def detectAndTrack(BGR_Image, MODEL, TRACKER_PATH, db):
    global TrackStatusDict, count_inside, count_outside
    count_detected_person = 0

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
    # polygon_pts = np.array([[340, 100], [340, 480], [640, 480], [640, 100]])
    polygon_pts = np.array([[400, 60], [10, 480], [490, 480], [450, 60]])


    # draw polygon mask
    cv2.fillPoly(polygon_mask, pts=[polygon_pts],
                 color=(0, 128, 0), lineType=1)
    cv2.addWeighted(BGR_Image_copy, 0.8, polygon_mask, 0.3, 0.0, masked_image)

    # do detection on all parts of image
    detection_result = MODEL.track(
        BGR_Image, imgsz=640, half=True, tracker=TRACKER_PATH, verbose=False)
    t = time.localtime()
    detected_time = time.strftime("%H:%M:%S", t)

   # get detection bbox
    for result in detection_result:
        # result.boxes is the Boxes object, which contains all detection info
        boxes = result.boxes

    for box in boxes:
        # Confidence Score
        confidence = box.conf[0].item()

        # Class ID
        class_id = int(box.cls[0].item())

        # Class Name
        class_name = class_list[class_id]

        # count only person (human)
        if class_name == "person" and confidence >= 0.60:
            count_detected_person += 1

            # get object track id
            TrackId = int(box.id[0].item())

            # Bounding Box Coordinates
            x1, y1, x2, y2 = map(int, box.xyxy[0].tolist())
            bbox = [x1, y1, x2-x1, y2-y1]

            # get circle at center bbox
            MidX = int((x1+x2)/2)
            MidY = int((y1+y2)/2)
            centroid = (MidX, MidY)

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

            elif is_new_track and current_state == "outside":
                count_outside += 1

            TrackStatusDict[TrackId] = current_state

            # database for detected object
            try:
                log_sql = """
                INSERT INTO DetectionLog (class_name, detected_time) 
                VALUES (?, ?);
                """
                db.execute(log_sql, (class_name, detected_time))
            except sqlite3.Error as e:
                print(f"DB Log Error: {e}")

            except sqlite3.Error as e:
                print(f"Table DetectionLog Error in generator: {e}")

            # Draw bbox and class label
            full_label = class_name + " " + "id: " + \
                str(TrackId) + " " + str(round(confidence, 2))

            # fill rectangle for text
            cv2.rectangle(masked_image, (x1, y1-10), (x2, y1), (255, 0, 0), -1)
            cv2.putText(masked_image, str(full_label), (x1+3, y1-3),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

            # draw bbox rect
            cv2.rectangle(detected_image, (x1, y1), (x2, y2), (255, 0, 0), 3)

            # draw centroid
            cv2.circle(detected_image, centroid, 2, (0, 0, 255), 2)

    # update database for counter
    t1 = time.localtime()
    upload_time = time.strftime("%H:%M:%S", t1)
    try:
        sql_query = """
                INSERT INTO ObjectCounts (counter_inside, counter_outside,counter_detected_person, time_uploaded)
                VALUES (?, ?, ?, ?);
                """
        db.execute(
            sql_query,
            (count_inside, count_outside, count_detected_person, upload_time)
        )

        db.commit()
    except sqlite3.Error as e:
        print(f"Table ObjectCounts Error in generator: {e}")

    return masked_image


def gen_frames():
    # need to adjust this path to position of the video file
    VIDEO_PATH = "D:/project/Synapsis_Challenges/app/flaskr/videos/Video1.mp4"
    MODEL_PATH = "yolo11n.pt"
    TRACKER_PATH = "bytetrack.yaml"

    # --- Load Model ---
    YOLO_Model = YOLO(model=MODEL_PATH)
    YOLO_Model.to("cuda")

    # connect to DB
    db_conn = sqlite3.connect(DATABASE, detect_types=sqlite3.PARSE_DECLTYPES)

    if YOLO_Model is not None:
        cap = cv2.VideoCapture(VIDEO_PATH)
        if not cap.isOpened():
            print("Error: Could not Open Video File")
        else:
            print("Video file opened successfully")

        while True:
            ret, frame = cap.read()
            if not ret:

                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                ret, frame = cap.read()

                if not ret:
                    print("End of video or error occurred.")
                    break

            # resize
            frame = cv2.resize(frame, (640, 480))
            detectedFrame = detectAndTrack(
                frame, YOLO_Model, TRACKER_PATH, db_conn)

            # encode
            retEnc, buffer = cv2.imencode(".jpg", detectedFrame)

            frame_bytes = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
    else:
        print("error, failed to load model")


# create routing endpoint
@app.route("/")
def main():
    return render_template("index.html")


@app.route("/api/video_feed")
def video_feed():
    return Response(gen_frames(), mimetype="multipart/x-mixed-replace; boundary=frame")


@app.route("/api/stats/live")
def get_count():
    db = get_db()

    count_row = db.execute(
        'SELECT counter_inside, counter_outside, counter_detected_person FROM ObjectCounts ORDER BY id DESC LIMIT 1'
    ).fetchone()

    current_inside = count_row['counter_inside'] if count_row else 0
    current_outside = count_row['counter_outside'] if count_row else 0
    current_detected = count_row['counter_detected_person'] if count_row else 0

    return jsonify({
        'count_inside': current_inside,
        'count_outside': current_outside,
        'counter_detected_person': current_detected

    })


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True, threaded=True)
