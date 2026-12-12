import cv2
# read image and store in var
img = cv2.imread("s4.png")
# print image size
print(img.size) #type:ignore
# print image data type
print(img.dtype)  # type:ignore
# print image shape
print(img.shape)  # type:ignore
# where height, width, image channels(rgb)
print(f"height {img.shape[0]} width {img.shape[1]} channels {img.shape[2]}")  #type:ignore
