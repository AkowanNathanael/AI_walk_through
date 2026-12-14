import cv2 as cv
from ultralytics import YOLO
model = YOLO("yolo26n.pt")
video = cv.VideoCapture(0)
while True:
    success, frame = video.read()
    annotated=model(frame)
    cv.imshow("vid", annotated[0].plot())
    if cv.waitKey(1) & 0xFF == ord("q"):
        break


video.release()
cv.destroyAllWindows()
