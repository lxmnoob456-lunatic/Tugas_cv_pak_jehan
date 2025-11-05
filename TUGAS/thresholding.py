import numpy as np
import cv2
import os

image = cv2.imread("foto.jpg")
image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
blurred = cv2.GaussianBlur(image, (5, 5), 0)
cv2.imshow("Image", image)
(T, threst) = cv2.threshold(blurred, 155, 255, cv2.THRESH_BINARY)
cv2.imshow("Thresholded Binary", threst)

(T, threstInv) = cv2.threshold(blurred, 155, 255, cv2.THRESH_BINARY_INV)
cv2.imshow("Thresholded Binary Inverse", threstInv)

cv2.show("foto", cv2.bitwise_and(image, image, mask=threstInv))
cv2.waitKey(0)