import cv2
import numpy as np
import matplotlib.pyplot as plt

# خواندن تصاویر
img1 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q9\1.png", cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q9\2.png", cv2.IMREAD_GRAYSCALE)

# بررسی وجود تصاویر
if img1 is None or img2 is None:
    raise FileNotFoundError("One or both images not found!")

# چاپ اطلاعات تصویر 1
print("Image 1 Shape:", img1.shape)
print("Image 1 Data Type:", img1.dtype)
print("Image 1 Min Intensity:", np.min(img1))
print("Image 1 Max Intensity:", np.max(img1))
print("Image 1 Mean:", np.mean(img1))

# چاپ اطلاعات تصویر 2
print("\nImage 2 Shape:", img2.shape)
print("Image 2 Data Type:", img2.dtype)
print("Image 2 Min Intensity:", np.min(img2))
print("Image 2 Max Intensity:", np.max(img2))
print("Image 2 Mean:", np.mean(img2))

# محاسبه کشش کنتراست برای تصویر 1
r_min1 = np.min(img1)
r_max1 = np.max(img1)
stretched1 = ((img1 - r_min1) / (r_max1 - r_min1) * 255).astype(np.uint8)

# محاسبه کشش کنتراست برای تصویر 2
r_min2 = np.min(img2)
r_max2 = np.max(img2)
stretched2 = ((img2 - r_min2) / (r_max2 - r_min2) * 255).astype(np.uint8)

# چاپ اطلاعات تصویر 1 پس از کشش کنتراست
print("\nAfter Contrast Stretching (Image 1):")
print("Min:", np.min(stretched1))
print("Max:", np.max(stretched1))
print("Mean:", np.mean(stretched1))

# چاپ اطلاعات تصویر 2 پس از کشش کنتراست
print("\nAfter Contrast Stretching (Image 2):")
print("Min:", np.min(stretched2))
print("Max:", np.max(stretched2))
print("Mean:", np.mean(stretched2))

# نمایش تصاویر
plt.figure(figsize=(12, 6))

plt.subplot(2, 2, 1)
plt.imshow(img1, cmap='gray', vmin=0, vmax=255)
plt.title("Image 1 Original")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(stretched1, cmap='gray', vmin=0, vmax=255)
plt.title("Image 1 Contrast Stretching")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(img2, cmap='gray', vmin=0, vmax=255)
plt.title("Image 2 Original")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(stretched2, cmap='gray', vmin=0, vmax=255)
plt.title("Image 2 Contrast Stretching")
plt.axis("off")

plt.tight_layout()
plt.show()