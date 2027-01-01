import cv2
import numpy as np
import matplotlib.pyplot as plt

# خواندن تصویر
img = cv2.imread(r"D:\uni\Compter vision\homework 1\Q2\low_contrast.png", cv2.IMREAD_GRAYSCALE)

# بررسی اینکه تصویر خوانده شده باشد
if img is None:
    raise FileNotFoundError("Image not found!")

# اطلاعات تصویر اصلی
print("Shape:", img.shape)
print("Data Type:", img.dtype)
print("Original Min Intensity:", np.min(img))
print("Original Max Intensity:", np.max(img))
print("Original Mean:", np.mean(img))

# -----------------------------
# Contrast Stretching
# -----------------------------
r_min = np.min(img)
r_max = np.max(img)

stretched = ((img - r_min) / (r_max - r_min) * 255).astype(np.uint8)

print("\nAfter Contrast Stretching:")
print("Min:", np.min(stretched))
print("Max:", np.max(stretched))
print("Mean:", np.mean(stretched))

# -----------------------------
# نمایش تصویرها
# -----------------------------
plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
plt.imshow(img, cmap='gray', vmin=0, vmax=255)
plt.title("Original")
plt.axis('off')

plt.subplot(1,2,2)
plt.imshow(stretched, cmap='gray', vmin=0, vmax=255)
plt.title("Contrast Stretching")
plt.axis('off')

plt.tight_layout()
plt.show()
