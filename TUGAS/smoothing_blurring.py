import cv2
import numpy as np
import matplotlib.pyplot as plt

# Load gambar (BGR -> RGB supaya warna benar di Matplotlib)
image = cv2.imread("foto.jpg")
if image is None:
    print("Gambar tidak ditemukan! Pastikan 'foto.jpg' ada di folder yang sama.")
    exit()

image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

# ----- 1. AVERAGE BLUR -----
blur_avg = cv2.blur(image, (7, 7))

# ----- 2. GAUSSIAN BLUR -----
blur_gauss = cv2.GaussianBlur(image, (7, 7), 0)

# ----- 3. MEDIAN BLUR -----
blur_median = cv2.medianBlur(image, 7)

# ----- 4. BILATERAL FILTER -----
blur_bilateral = cv2.bilateralFilter(image, 15, 75, 75)

# ---- DISPLAY WITH MATPLOTLIB ----
titles = ["Original", "Average Blur", "Gaussian Blur", "Median Blur", "Bilateral Filter"]
images = [image, blur_avg, blur_gauss, blur_median, blur_bilateral]

plt.figure(figsize=(12, 6))

for i in range(5):
    plt.subplot(2, 3, i + 1)
    plt.imshow(images[i])
    plt.title(titles[i])
    plt.axis("off")

plt.tight_layout()
plt.show()
