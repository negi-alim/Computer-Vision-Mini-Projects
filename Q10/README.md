# Q10 – Image Sharpening and Blurring Using Spatial Filters

## Problem Statement

Using the image processing methods learned so far, sharpen the image `Q10_1` and make the image `Q10_2` smoother (blurrier).

## Project Description

This project demonstrates two common image enhancement techniques using spatial filtering:

- **Image Sharpening:** Enhances edges and fine details in an image to make it appear sharper.
- **Image Blurring:** Reduces fine details and smooths intensity variations to create a softer appearance.

A high-frequency enhancement technique based on Unsharp Masking is used to sharpen the first image, while a Gaussian low-pass filter is applied to the second image.

Both input images are processed in grayscale.

## Input Images

| Image | Description |
|---|---|
| `Q10_1.jpg` | The input image to be sharpened. |
| `Q10_2.jpg` | The input image to be blurred. |

## Part A – Image Sharpening

To sharpen `Q10_1.jpg`, Unsharp Masking is used.

First, a Gaussian Blur is applied to the original image to produce a low-pass version. Then, the blurred image is subtracted from the original image to emphasize high-frequency information, such as edges and fine details.

The sharpening operation is performed using the following weighted combination:

\[
\text{Sharp}=(1+\alpha)\times\text{Original}-\alpha\times\text{Blurred}
\]

In this implementation, the sharpening strength is set to `alpha = 1.5`.

This technique makes edges and details more prominent. However, increasing the sharpening strength too much may also amplify noise and create unnatural-looking edges.

## Part B – Image Blurring

To make `Q10_2.jpg` smoother, a Gaussian low-pass filter is applied using OpenCV's `GaussianBlur()` function.

A Gaussian kernel of size `5 × 5` is used:

```python
blurred2 = cv2.GaussianBlur(img2, (5, 5), 0)
```

The filter reduces rapid intensity variations and fine details by smoothing neighboring pixels.

As a result, the image becomes softer and less detailed. This technique can also help reduce small variations and noise.

## Code Implementation

**Python File:** `Q10.py`

The implementation follows these steps:

1. Import OpenCV, NumPy, and Matplotlib.
2. Read both input images in grayscale.
3. Check whether the images have been loaded successfully.
4. Apply Gaussian Blur to `Q10_2.jpg` using a `5 × 5` kernel.
5. Create a blurred version of `Q10_1.jpg` using Gaussian Blur.
6. Apply Unsharp Masking to the first image with `alpha = 1.5` to enhance its edges and details.
7. Display the original and processed images using Matplotlib.

## Output

The program displays four images in a `2 × 2` layout:

| Position | Displayed Image |
|---|---|
| Top-left | Original `Q10_1` |
| Top-right | Sharpened `Q10_1` |
| Bottom-left | Original `Q10_2` |
| Bottom-right | Blurred `Q10_2` |

The results are displayed using Matplotlib. The current implementation does not save the processed images as separate files.

## Results and Analysis

- **Sharpened Image (`Q10_1`):** The sharpening operation enhances edges and fine details, making the image appear clearer and more defined. The effect is controlled by the sharpening parameter `alpha`.
- **Blurred Image (`Q10_2`):** Gaussian filtering smooths the image by reducing fine details and rapid intensity changes. Consequently, the processed image appears softer than the original.

The results demonstrate how low-pass filtering can reduce high-frequency information and create a smoother image, while Unsharp Masking enhances high-frequency details to produce a sharper appearance.

## Technologies Used

- **Python** – Main programming language.
- **OpenCV** – Image loading, Gaussian filtering, and image sharpening operations.
- **NumPy** – Numerical operations and image processing calculations.
- **Matplotlib** – Displaying and comparing the original and processed images.

## How to Run

### 1. Install Dependencies

```bash
pip install opencv-python numpy matplotlib
```

### 2. Project Structure

```text
Q10/
│
├── Q10.py
├── Q10_1.jpg
└── Q10_2.jpg
```

### 3. Run the Program

Make sure both input images are located in the same directory as the Python script, then execute:

```bash
python Q10.py
```

The program will display the original and processed images for comparison.

## Author

**Negar Alimohammadian**

- GitHub: [negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)
