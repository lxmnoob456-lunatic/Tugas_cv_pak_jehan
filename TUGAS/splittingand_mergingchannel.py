import cv2
import numpy as np

# Membaca gambar
image = cv2.imread("foto.jpg")

# Pisahkan channel BGR
B, G, R = cv2.split(image)

# Membuat gambar channel menjadi 3 channel (agar bisa ditampilkan normal)
zeros = np.zeros_like(B)
red_img = cv2.merge([zeros, zeros, R])
green_img = cv2.merge([zeros, G, zeros])
blue_img = cv2.merge([B, zeros, zeros])

# Resize biar muat di layar (opsional)
image = cv2.resize(image, (300, 300))
red_img = cv2.resize(red_img, (300, 300))
green_img = cv2.resize(green_img, (300, 300))
blue_img = cv2.resize(blue_img, (300, 300))

# Gabungkan secara horizontal (side by side)
top_row = np.hstack([image, red_img])
bottom_row = np.hstack([green_img, blue_img])
final_display = np.vstack([top_row, bottom_row])

# Tampilkan
cv2.imshow("Side by Side (Original - R - G - B)", final_display)
cv2.waitKey(0)
cv2.destroyAllWindows()
