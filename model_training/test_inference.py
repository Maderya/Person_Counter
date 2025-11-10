import time
from ultralytics import YOLO
import cv2
import numpy as np

# model = YOLO("D:\project\Synapsis_Challenges\model_training\yolo11.yaml")
# model = YOLO("D:\project\Synapsis_Challenges\model_training\yolo11n.pt")
# model.to("cuda")


t = time.localtime()
current_time = time.strftime("%d-%m-%y %H:%M:%S", t)
print(current_time)

# if model is not None:
#     print("model loaded")

# results = model(["D:\project\Synapsis_Challenges\IMG_8729.JPG"])

# image = cv2.imread(
#     "D:\project\Synapsis_Challenges\model_training\IMG_3280.JPG")
# img_rsz = cv2.resize(image, dsize=(640, 480))

# results = model.predict(source=img_rsz,
#                         )

# result_track = model.track(source=img_rsz, show=True,
#                            tracker="./botsort.yaml")
# for result in result_track:
# boxes = result.boxes  # Boxes object for bounding box outputs
# masks = result.masks  # Masks object for segmentation masks outputs
# keypoints = result.keypoints  # Keypoints object for pose outputs
# probs = result.probs  # Probs object for classification outputs
# obb = result.obb  # Oriented boxes object for OBB outputs
# result.show()  # display to screen
# result.save(filename="result.jpg")  # save to disk
# height, width = img_rsz.shape[:2]
# changed_height, changed_width = int(height/2), int(width/2)
# masked_image = img_rsz
# pts = np.array([[0, changed_height], [changed_width, height],
#                [width, changed_height], [changed_width, 0]], dtype=np.int32)
# # cv2.polylines(img_rsz, pts=[pts],
# #               isClosed=True, color=(0, 0, 255), thickness=5)
# polygon_mask = np.zeros((height, width, 3), np.uint8)*255
# polygon_color = np.array([128, 0, 128], dtype=np.uint8)
# cv2.fillPoly(polygon_mask, pts=[pts], color=[polygon_color], lineType=1)
# cv2.addWeighted(img_rsz, 0.8, polygon_mask, 0.6, 0.0, masked_image)

# # for box in boxes:
#     x1, y1, x2, y2 = map(int, box.xyxy[0])
#     cls = int(box.cls[0])
#     score = float(box.conf[0])
#     label = str("Person")
#     cv2.rectangle(img_rsz, (x1, y1), (x2, y2), (255, 0, 0), 2)
#     cv2.putText(img_rsz, label, (x1, y1-20),
#                 cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)

# cv2.imshow("result ", masked_image)
# cv2.waitKey(0)
# print("End of the line")
