import cv2
import numpy as np
import matplotlib.pyplot as plt

# خواندن تصاویر grayscale
img1 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q10\Q10_1.jpg", 0)
img2 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q10\Q10_2.jpg", 0)

# بررسی وجود تصاویر
if img1 is None or img2 is None:
    raise FileNotFoundError("Images not found!")

# اعمال فیلتر پایین‌گذر روی Q10_2
blurred2 = cv2.GaussianBlur(img2, (5, 5), 0)

# ساخت تصویر شارپ برای Q10_1
lowpass1 = cv2.GaussianBlur(img1, (5, 5), 0)
alpha = 1.5
sharp1 = cv2.addWeighted(img1, 1 + alpha, lowpass1, -alpha, 0)

# نمایش نتایج
plt.figure(figsize=(10, 6))

plt.subplot(2, 2, 1)
plt.imshow(img1, cmap='gray')
plt.title("Q10_1")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(sharp1, cmap='gray')
plt.title("Q10_1 Sharpened")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(img2, cmap='gray')
plt.title("Q10_2")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(blurred2, cmap='gray')
plt.title("Q10_2 Blurred")
plt.axis("off")

plt.tight_layout()
plt.show()