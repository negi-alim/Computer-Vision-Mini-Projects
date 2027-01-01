import cv2
import numpy as np
import matplotlib.pyplot as plt

# خواندن تصاویر grayscale
img1 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q6\1.png", 0)
img2 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q6\2.png", 0)

# بررسی وجود تصاویر
if img1 is None or img2 is None:
    raise FileNotFoundError("Images not found!")

# اعمال فیلتر پایین‌گذر (کمتر بلور کردن با کرنل کوچکتر)
lowpass1 = cv2.GaussianBlur(img1, (5, 5), 0)
lowpass2 = cv2.GaussianBlur(img2, (5, 5), 0)

# ساخت تصویر شارپ (Unsharp Masking)
alpha = 1.5
sharp1 = cv2.addWeighted(img1, 1 + alpha, lowpass1, -alpha, 0)
sharp2 = cv2.addWeighted(img2, 1 + alpha, lowpass2, -alpha, 0)

# نمایش نتایج
plt.figure(figsize=(10, 6))

plt.subplot(2, 3, 1)
plt.imshow(img1, cmap='gray')
plt.title("1 Original")
plt.axis("off")

plt.subplot(2, 3, 2)
plt.imshow(lowpass1, cmap='gray')
plt.title("1 Low-Pass")
plt.axis("off")

plt.subplot(2, 3, 3)
plt.imshow(sharp1, cmap='gray')
plt.title("1 Sharpened")
plt.axis("off")

plt.subplot(2, 3, 4)
plt.imshow(img2, cmap='gray')
plt.title("2 Original")
plt.axis("off")

plt.subplot(2, 3, 5)
plt.imshow(lowpass2, cmap='gray')
plt.title("2 Low-Pass")
plt.axis("off")

plt.subplot(2, 3, 6)
plt.imshow(sharp2, cmap='gray')
plt.axis("off")
plt.title("2 Sharpened")

plt.tight_layout()
plt.show()