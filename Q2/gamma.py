import cv2
import numpy as np
import matplotlib.pyplot as plt

# خواندن تصویر
img = cv2.imread( r"D:\uni\Compter vision\homework 1\Q2\low_contrast.png", cv2.IMREAD_GRAYSCALE)

# بررسی اینکه تصویر خوانده شده باشد
if img is None:
    raise FileNotFoundError("Image not found!")

# اطلاعات تصویر
print("Shape:", img.shape)
print("Data Type:", img.dtype)
print("Min Intensity:", np.min(img))
print("Max Intensity:", np.max(img))
print("Original Mean:", np.mean(img))

# مقادیر گاما
gammas = [0.5, 1.5, 2.5]

# ذخیره خروجی‌ها
results = []

for gamma in gammas:

    normalized = img.astype(np.float32) / 255.0

    gamma_corrected = np.power(normalized, gamma)

    gamma_corrected = np.uint8(gamma_corrected * 255)

    results.append(gamma_corrected)

    print(f"\nGamma = {gamma}")
    print("Mean =", np.mean(gamma_corrected))
    print("Min =", np.min(gamma_corrected))
    print("Max =", np.max(gamma_corrected))

# -----------------------------
# نمایش تصاویر
# -----------------------------

plt.figure(figsize=(16,4))

plt.subplot(1,4,1)
plt.imshow(img, cmap='gray', vmin=0, vmax=255)
plt.title("Original")
plt.axis('off')

for i, result in enumerate(results):

    plt.subplot(1,4,i+2)
    plt.imshow(result, cmap='gray', vmin=0, vmax=255)
    plt.title(f"Gamma = {gammas[i]}")
    plt.axis('off')

plt.tight_layout()
plt.show()
