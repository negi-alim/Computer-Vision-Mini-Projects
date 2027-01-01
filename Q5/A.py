import cv2
import numpy as np
import matplotlib.pyplot as plt

# خواندن تصاویر grayscale
img1 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q5\Q5.jfif", cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q5\another_example.jpg", cv2.IMREAD_GRAYSCALE)

# بررسی صحت خواندن تصاویر
if img1 is None or img2 is None:
    raise FileNotFoundError("One or both images not found!")

# اعمال equalization
eq1 = cv2.equalizeHist(img1)
eq2 = cv2.equalizeHist(img2)

# چاپ آمار ساده
print("Q5 Mean:", np.mean(img1))
print("Q5 Equalized Mean:", np.mean(eq1))
print("Another Mean:", np.mean(img2))
print("Another Equalized Mean:", np.mean(eq2))

# نمایش نتایج
plt.figure(figsize=(12, 6))

plt.subplot(2, 2, 1)
plt.imshow(img1, cmap='gray')
plt.title("Q5 Original")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(eq1, cmap='gray')
plt.title("Q5 Equalized")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(img2, cmap='gray')
plt.title("Another Original")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(eq2, cmap='gray')
plt.title("Another Equalized")
plt.axis("off")

plt.tight_layout()
plt.show()