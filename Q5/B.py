import cv2
import numpy as np
import matplotlib.pyplot as plt

# خواندن تصاویر grayscale
img1 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q5\Q5.jfif", cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q5\another_example.jpg", cv2.IMREAD_GRAYSCALE)

# بررسی وجود تصاویر
if img1 is None or img2 is None:
    raise FileNotFoundError("One or both images not found!")

# کاهش روشنایی تصویر
dark1 = cv2.convertScaleAbs(img1, alpha=1.0, beta=-40)
dark2 = cv2.convertScaleAbs(img2, alpha=1.0, beta=-40)

# اعمال equalization روی تصویر تیره
eq_dark1 = cv2.equalizeHist(dark1)
eq_dark2 = cv2.equalizeHist(dark2)

# نمایش تصاویر
plt.figure(figsize=(14, 8))

plt.subplot(3, 2, 1)
plt.imshow(img1, cmap='gray')
plt.title("Q5 Original")
plt.axis("off")

plt.subplot(3, 2, 2)
plt.imshow(img2, cmap='gray')
plt.title("Another Original")
plt.axis("off")

plt.subplot(3, 2, 3)
plt.imshow(dark1, cmap='gray')
plt.title("Q5 Darkened")
plt.axis("off")

plt.subplot(3, 2, 4)
plt.imshow(dark2, cmap='gray')
plt.title("Another Darkened")
plt.axis("off")

plt.subplot(3, 2, 5)
plt.imshow(eq_dark1, cmap='gray')
plt.title("Q5 Equalized After Dark")
plt.axis("off")

plt.subplot(3, 2, 6)
plt.imshow(eq_dark2, cmap='gray')
plt.axis("off")
plt.title("Another Equalized After Dark")

plt.tight_layout()
plt.show()