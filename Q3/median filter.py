import cv2

img = cv2.imread(r"D:\uni\Compter vision\homework 1\Q3\Q3.jpg")

# فیلتر میانه با کرنل 3x3
median = cv2.medianBlur(img, 3)

cv2.imshow("Original", img)
cv2.imshow("Median Filter", median)
cv2.waitKey(0)
cv2.destroyAllWindows()