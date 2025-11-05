import cv2
import os
import numpy as np

img_path = os.path.join(".", "img/foto.jpg")
image = cv2.imread("C:/TGS_jehan/foto.jpg")

height = image.shape[0]
width = image.shape[1]
center = (width // 2, height // 2)

matrix = cv2.getRotationMatrix2D(center, 90, 1.0)
rotated = cv2.warpAffine(image, matrix, (width, height))
cv2.imshow("rotated", rotated)
cv2.waitKey(0)