import cv2
import numpy as np

# خواندن تصاویر grayscale
img1 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q8\1.png", 0)
img2 = cv2.imread(r"D:\uni\Compter vision\homework 1\Q8\2.png", 0)

# بررسی وجود تصاویر
if img1 is None or img2 is None:
    raise FileNotFoundError("Images not found!")

# ورودی کاربر برای اندازه پنجره و گام
win_size = int(input("Window size (e.g. 8, 16): "))
stride = int(input("Stride (e.g. 4, 8): "))

# آستانه واریانس برای تشخیص نیاز به ترمیم
variance_threshold = 500  

# تابع بررسی تصویر
def check_restoration(img, win_size, stride, variance_threshold):
    high_var_count = 0
    total_windows = 0
    h, w = img.shape
    # Sliding Window
    for i in range(0, h - win_size + 1, stride):
        for j in range(0, w - win_size + 1, stride):
            window = img[i:i+win_size, j:j+win_size]  # استخراج پنجره
            var = np.var(window)  # محاسبه واریانس
            total_windows += 1
            if var > variance_threshold:
                high_var_count += 1
    ratio = high_var_count / total_windows  # نسبت پنجره‌های پر واریانس
    return ratio

# تحلیل تصویر اول
ratio1 = check_restoration(img1, win_size, stride, variance_threshold)
print("\nImage 1 Analysis:")
print("High variance ratio:", ratio1)
if ratio1 > 0.3:
    print("Image 1 needs restoration.")
else:
    print("Image 1 is OK.")

# تحلیل تصویر دوم
ratio2 = check_restoration(img2, win_size, stride, variance_threshold)
print("\nImage 2 Analysis:")
print("High variance ratio:", ratio2)
if ratio2 > 0.3:
    print("Image 2 needs restoration.")
else:
    print("Image 2 is OK.")