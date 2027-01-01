import cv2
import matplotlib.pyplot as plt

images = [
    r"D:\uni\Compter vision\homework 1\Q1\dark.jpg",
    r"D:\uni\Compter vision\homework 1\Q1\bright.jpg",
    r"D:\uni\Compter vision\homework 1\Q1\texture1.jpg",
    r"D:\uni\Compter vision\homework 1\Q1\texture2.jpg",
    r"D:\uni\Compter vision\homework 1\Q1\pattern1.jpg",
    r"D:\uni\Compter vision\homework 1\Q1\pattern2.jpg"
]

for img_path in images:

    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)

    hist = cv2.calcHist(
        [img],
        [0],
        None,
        [256],
        [0, 256]
    )

    plt.figure(figsize=(10,4))

    plt.subplot(1,2,1)
    plt.imshow(img, cmap='gray')
    plt.title(img_path)
    plt.axis('off')

    plt.subplot(1,2,2)
    plt.plot(hist)
    plt.title("Histogram")
    plt.xlabel("Gray Level")
    plt.ylabel("Number of Pixels")

    plt.tight_layout()
    plt.show()