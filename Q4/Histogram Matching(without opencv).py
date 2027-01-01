import cv2
import numpy as np
import matplotlib.pyplot as plt

# خواندن تصاویر به صورت grayscale (تک کاناله)
img = cv2.imread(r"D:\uni\Compter vision\homework 1\Q4\Q4.jpg", 0)
ref = cv2.imread(r"D:\uni\Compter vision\homework 1\Q4\Q4_ref.jpg", 0)

# اندازه شدت‌ها (0 تا 255)
L = 256

# 1. هیستوگرام‌ها
hist_img = np.zeros(L)
hist_ref = np.zeros(L)

h_img, w_img = img.shape
h_ref, w_ref = ref.shape

for i in range(h_img):
    for j in range(w_img):
        hist_img[img[i, j]] += 1

for i in range(h_ref):
    for j in range(w_ref):
        hist_ref[ref[i, j]] += 1

# 2. نرمال‌سازی هیستوگرام‌ها
hist_img = hist_img / hist_img.sum()
hist_ref = hist_ref / hist_ref.sum()

# 3. CDF
cdf_img = np.cumsum(hist_img)
cdf_ref = np.cumsum(hist_ref)

# 4. ساخت mapping
mapping = np.zeros(L, dtype=np.uint8)

for i in range(L):
    diff = np.abs(cdf_img[i] - cdf_ref)
    mapping[i] = np.argmin(diff)

# 5. اعمال mapping روی تصویر
matched = np.zeros_like(img)

for i in range(h_img):
    for j in range(w_img):
        matched[i, j] = mapping[img[i, j]]

# نمایش نتایج
cv2.imshow("Input", img)
cv2.imshow("Reference", ref)
cv2.imshow("Matched", matched)

cv2.waitKey(0)
cv2.destroyAllWindows()