from ultralytics import YOLO
import cv2 as cv
img = cv.imread("t.jpg")
model = YOLO("yolo26n.pt")
res = model(img)
print(res)
a = res[0].plot()  # type:ignore
cv.imshow("a", cv.resize(a, (600, 600)))
cv.waitKey(0)
cv.destroyAllWindows()
