# Q8 – Image Restoration Requirement Detection Using a Sliding Window

## Problem Statement

Using a sliding window and continuously examining the pixels within each window, write a program that determines whether an input image requires restoration or not.

The user must be able to change the dimensions of the sliding window and its stride (step size).

## Project Description

This project implements a simple image analysis method to determine whether an input image may require restoration.

The program uses a **sliding window** approach to examine local regions of an image. Instead of analyzing the entire image as a single unit, it divides the image into smaller overlapping or non-overlapping windows and calculates the variance of pixel intensities within each window.

Based on the proportion of windows with high variance, the program classifies each image as either requiring restoration or being acceptable according to a predefined threshold.

Two grayscale images are analyzed using the same method.

## Input Images

The project uses two input images:

| File | Description |
|---|---|
| `1.png` | The first grayscale image used for restoration requirement analysis. |
| `2.png` | The second grayscale image used to compare the analysis results. |

Both images are loaded in grayscale mode using OpenCV. This allows the program to examine pixel intensity variations without processing separate color channels.

## Code Implementation

### Code File

`Q8.py`

### Code Explanation

The program uses Python, OpenCV, and NumPy to analyze the input images through a sliding window.

The implementation consists of the following steps:

### 1. Loading the Images

The two input images are loaded in grayscale mode using `cv2.imread()`.

The program checks whether both images have been loaded successfully. If either image cannot be found or read, a `FileNotFoundError` is raised.

### 2. Getting User Input

The user is asked to enter two parameters:

- **Window Size:** The dimensions of each square sliding window. For example, 8 or 16 represents an 8×8 or 16×16 window.
- **Stride:** The number of pixels the window moves horizontally or vertically in each step.

These parameters allow the user to control how the image is divided and examined.

### 3. Defining the Variance Threshold

A fixed variance threshold of `500` is defined:

```python
variance_threshold = 500
```

The variance of pixel intensities is used as a measure of local intensity variation within each window.

A window is considered a high-variance window if its variance exceeds this threshold.

### 4. Sliding Window Analysis

The `check_restoration()` function performs the main analysis.

It receives the image, window size, stride, and variance threshold as inputs.

The function moves the window across the image using two nested loops:

- The outer loop moves the window vertically.
- The inner loop moves the window horizontally.

At each position, a local image region is extracted:

```python
window = img[i:i+win_size, j:j+win_size]
```

The variance of the extracted region is then calculated using:

```python
var = np.var(window)
```

The program counts the total number of examined windows and the number of windows whose variance exceeds the predefined threshold.

### 5. Calculating the High-Variance Ratio

After examining all possible window positions, the function calculates the ratio of high-variance windows to the total number of windows:

\[
\text{Ratio} =
\frac{\text{High-Variance Windows}}
{\text{Total Windows}}
\]

This ratio represents the proportion of analyzed regions whose pixel intensity variance exceeds the threshold.

### 6. Determining Whether Restoration Is Needed

The program uses `0.3` as the decision threshold.

For each image:

- If the high-variance ratio is greater than `0.3`, the program reports that the image needs restoration.
- Otherwise, the image is considered acceptable.

The analysis is performed separately for both input images.

## Output

The program produces console output rather than displaying or saving processed images.

For each input image, the following information is printed:

- The image being analyzed.
- Its high-variance ratio.
- The final classification.

Example output format:

```text
Window size (e.g. 8, 16): 8
Stride (e.g. 4, 8): 4

Image 1 Analysis:
High variance ratio: [calculated value]
Image 1 needs restoration.

Image 2 Analysis:
High variance ratio: [calculated value]
Image 2 is OK.
```

The actual ratios and classifications depend on the input images and the window parameters selected by the user.

## Effect of Window Size and Stride

The window size and stride affect how the image is analyzed.

- **Smaller windows** examine local image regions in greater detail and can detect smaller areas with different intensity characteristics.
- **Larger windows** examine broader regions and provide a more general assessment of local intensity variation.
- **Smaller strides** produce more overlapping windows and a denser analysis.
- **Larger strides** reduce the number of examined windows and make the analysis less dense.

Changing these parameters can therefore affect the calculated high-variance ratio and the final classification.

## Technologies Used

- **Python**
- **OpenCV (`cv2`)** – Loading grayscale images.
- **NumPy** – Extracting image regions and calculating pixel intensity variance.

## How to Run

### 1. Install the Required Libraries

```bash
pip install opencv-python numpy
```

### 2. Project Structure

```text
Q8/
│
├── Q8.py
├── 1.png
├── 2.png
└── README.md
```

### 3. Run the Script

```bash
python Q8.py
```

After running the program, enter the desired window size and stride when prompted.

Make sure both input images are located in the same directory as the Python script, or update the image paths in the code accordingly.

## Important Note

This implementation uses local pixel intensity variance as a heuristic for estimating whether an image requires restoration. A high variance does not necessarily indicate image damage, since natural textures and edges can also produce high variance. Similarly, low variance does not always mean that an image is damaged or needs restoration.

Therefore, the program provides a simple statistical assessment rather than a definitive image quality or restoration diagnosis.

## Author

**Negar Alimohammadian**

- GitHub: [negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)
