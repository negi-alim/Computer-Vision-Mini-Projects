# Q6 – Low-Pass and High-Pass Filtering

## Problem Statement

**A)** What changes do low-pass and high-pass filters each produce in an image?

**B)** Select several images, apply both filters to them, and report the results.

## Project Description

This project explores the effects of low-pass and high-pass filtering on grayscale images.

Two images are selected and processed using Gaussian Blur as a low-pass filter and Unsharp Masking as a sharpening technique based on high-pass information.

The results are displayed alongside the original images to compare the effects of both filtering approaches.

## Input Images

The project uses two grayscale images:

| File | Description |
|---|---|
| `1.png` | An image of an astronaut, used to examine the effects of filtering on objects, equipment, and fine structures. |
| `2.png` | An image of the Mona Lisa, used to examine the effects of filtering on facial details, hair, and background textures. |

Both images are loaded in grayscale mode using OpenCV.

## Part A – Theoretical Explanation

Low-pass and high-pass filters are among the most important filters in image processing.

### Low-Pass Filter

A low-pass filter removes fine details and reduces image noise, making the image smoother and more uniform.

In other words, it reduces rapid changes in pixel intensity and preserves relatively uniform regions of the image. In practice, this effect is commonly observed as **blurring**.

Low-pass filtering is useful for:

- Reducing noise.
- Smoothing images.
- Removing fine details and small intensity variations.

However, it can also blur sharp edges and reduce image clarity.

### High-Pass Filter

A high-pass filter focuses more on edges and important image details. By suppressing relatively uniform regions and emphasizing rapid intensity changes, it can make edges more prominent and the image appear sharper.

This is the main principle behind **image sharpening**, which enhances edges and structural details in an image.

High-pass information is useful in applications such as:

- Edge enhancement.
- Feature detection.
- Image structure analysis.
- Sharpening and detail enhancement.

However, high-pass filtering may also amplify existing noise and unwanted image variations.

## Part B – Code Implementation

### Code File

`highpass_lowpass.py`

### Code Explanation

The Python script applies low-pass filtering and image sharpening to both input images.

The implementation consists of the following steps:

### 1. Loading the Images

Both images are loaded in grayscale mode using `cv2.imread()` with the grayscale flag set to `0`.

The script also checks whether the images were loaded successfully. If either image cannot be found or read, a `FileNotFoundError` is raised.

### 2. Applying Low-Pass Filtering

The `cv2.GaussianBlur()` function is applied to both images using a 5×5 Gaussian kernel.

```python
lowpass1 = cv2.GaussianBlur(img1, (5, 5), 0)
lowpass2 = cv2.GaussianBlur(img2, (5, 5), 0)
```

Gaussian Blur smooths the images by reducing rapid intensity variations and suppressing fine details.

The resulting images are used as the low-pass filtered versions.

### 3. Applying Image Sharpening

The script uses **Unsharp Masking** to sharpen both images.

First, a blurred version of each image is already available from the previous step. The script then combines the original and blurred images using `cv2.addWeighted()`.

```python
alpha = 1.5

sharp1 = cv2.addWeighted(img1, 1 + alpha, lowpass1, -alpha, 0)
sharp2 = cv2.addWeighted(img2, 1 + alpha, lowpass2, -alpha, 0)
```

The sharpening operation can be expressed as:

\[
I_{\text{sharp}} = I + \alpha(I-I_{\text{blur}})
\]

Where:

- \(I\) is the original image.
- \(I_{\text{blur}}\) is the Gaussian-blurred image.
- \(\alpha\) controls the sharpening strength.

The difference between the original and blurred images contains high-frequency information, such as edges and fine details. Adding this information back to the original image enhances its sharpness.

### 4. Displaying the Results

Matplotlib is used to display the original, low-pass filtered, and sharpened versions of both images in a 2×3 layout.

This makes it possible to compare the effects of both filtering techniques directly.

## Output

The script displays six images in a single figure:

| Position | Displayed Image |
|---|---|
| 1 | Original astronaut image |
| 2 | Astronaut image after low-pass filtering |
| 3 | Sharpened astronaut image |
| 4 | Original Mona Lisa image |
| 5 | Mona Lisa image after low-pass filtering |
| 6 | Sharpened Mona Lisa image |

**Note:** The current script displays the results using Matplotlib but does not automatically save the output figure.

## Results and Analysis

### Low-Pass Filtering Results

After applying the low-pass filter, both images become smoother and more uniform.

Fine details and sharp edges are partially blurred, giving the images a softer appearance. This happens because high-frequency components, which usually contain fine details, textures, and rapid intensity changes, are attenuated.

In the astronaut image, some equipment details and thin lines become less distinguishable. Similarly, in the Mona Lisa image, facial textures and background details become smoother and less visible.

Therefore, low-pass filtering is more suitable for noise reduction and image smoothing, but it reduces the visibility of fine details.

### High-Pass Filtering and Sharpening Results

In contrast, the sharpened images have clearer edges and greater local contrast.

In the astronaut image, object boundaries, equipment, and structural details become more prominent, making the image appear sharper.

Similarly, in the Mona Lisa image, facial details, hair, and lines become more noticeable.

However, some existing noise and graininess are also amplified. This is a common characteristic of high-frequency enhancement because noise can contain rapid intensity variations similar to those found in edges.

### Overall Comparison

The results demonstrate the different purposes of the two filtering techniques:

- **Low-pass filtering** is useful for smoothing images and reducing noise, but it can remove fine details and blur edges.
- **High-pass-based sharpening** enhances edges and improves the visibility of details, but it may also amplify noise.

Therefore, the appropriate filtering technique depends on the intended image processing task.

## Technologies Used

- **Python**
- **OpenCV (`cv2`)** – Image loading, Gaussian filtering, and weighted image combination.
- **NumPy** – Numerical operations and image array handling.
- **Matplotlib** – Displaying and comparing the processed images.

## How to Run

### 1. Install the Required Libraries

```bash
pip install opencv-python numpy matplotlib
```

### 2. Project Structure

```text
Q6/
│
├── highpass_lowpass.py
├── 1.png
├── 2.png
├── Figure_1.png
└── README.md
```

### 3. Run the Script

```bash
python highpass_lowpass.py
```

Make sure both input images are located in the same directory as the Python script, or update the image paths in the code accordingly.

## Author

**Negar Alimohammadian**

- GitHub: [negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)
