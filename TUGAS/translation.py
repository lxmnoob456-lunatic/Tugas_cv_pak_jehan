import cv2
import numpy as np

# Langsung tentukan path gambar di sini
image_path = "foto.jpg"
image = cv2.imread(image_path)

# Cek apakah gambar berhasil dimuat
if image is None:
    print("Gambar tidak ditemukan! Pastikan nama file dan lokasi benar.")
    exit()

# Tampilkan gambar asli
cv2.imshow("Original", image)

# Geser gambar ke bawah dan kanan (x=25, y=50)
M = np.float32([[1, 0, 25], [0, 1, 50]])
shifted = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
cv2.imshow("Shifted Down and Right", shifted)

# Geser gambar ke atas dan kiri (x=-50, y=-90)
M = np.float32([[1, 0, -50], [0, 1, -90]])
shifted = cv2.warpAffine(image, M, (image.shape[1], image.shape[0]))
cv2.imshow("Shifted Up and Left", shifted)

cv2.waitKey(0)
cv2.destroyAllWindows()
