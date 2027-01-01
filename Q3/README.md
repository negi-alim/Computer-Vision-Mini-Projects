# Q3 — Median Filtering for Noise Reduction

## Problem Statement

**Question:**

In which situations is a median filter commonly used?

Apply a median filter to the provided image (`Q3`) and analyze the resulting output.

## Project Overview

This project explores the application of **Median Filtering** as a spatial filtering technique for image noise reduction.

The median filter is particularly effective at removing impulse noise, such as Salt-and-Pepper noise, while preserving important image structures and edges.

In this project, a noisy image is processed using a median filter with a 3×3 kernel. The original and filtered images are then displayed to examine the effectiveness of the filtering operation.

## Input Image

| Image File | Description |
|---|---|
| `Q3.jpg` | The original noisy image containing Salt-and-Pepper noise, visible as scattered black and white pixels across the rose and its background. |

## Implementation

**Source File:** `median filter.py`

The program is implemented in Python using OpenCV.

### Processing Steps

1. **Image Loading**

   The input image (`Q3.jpg`) is loaded using OpenCV's `cv2.imread()` function.

2. **Applying Median Filtering**

   The `cv2.medianBlur()` function is used to apply a median filter with a kernel size of 3×3.

   For each pixel, the filter examines its surrounding neighborhood and replaces the original pixel value with the median of the neighborhood values.

3. **Displaying Results**

   The original image and the filtered image are displayed in separate windows using OpenCV.

   The program waits for a keyboard input before closing the image windows.

## How Does a Median Filter Work?

A median filter is a nonlinear spatial filtering technique that replaces each pixel with the median value of the pixels within its neighborhood.

Unlike averaging filters, which calculate the mean of neighboring pixels, the median filter selects the middle value after sorting the neighborhood pixel intensities.

For example, consider the following 3×3 neighborhood:

\[
\begin{bmatrix}
10 & 12 & 11 \\
13 & 255 & 12 \\
11 & 10 & 12
\end{bmatrix}
\]

After sorting the values, the median is 12.

Therefore, the noisy center pixel (255) is replaced with 12.

This makes median filtering particularly effective against extreme intensity variations caused by impulse noise.

## When Is Median Filtering Used?

Median filtering is commonly used in situations where an image contains sudden and isolated intensity changes, particularly Salt-and-Pepper noise.

Its main applications include:

- **Salt-and-Pepper Noise Removal:** Eliminating randomly distributed black and white pixels.
- **Medical Image Processing:** Reducing noise while maintaining important structural boundaries.
- **Satellite and Remote Sensing Images:** Improving image quality when impulse noise is present.
- **General Image Enhancement:** Removing isolated noisy pixels while preserving significant edges and structures.

One of its main advantages over linear smoothing filters, such as mean filtering, is its ability to reduce impulse noise without introducing excessive edge blurring.

## Results and Analysis

### Original Image

The original image contains Salt-and-Pepper noise, which appears as scattered black and white pixels across the rose and its background.

These unwanted intensity variations reduce the visual quality of the image and make some details less distinguishable.

### Median Filter Output

After applying median filtering with a 3×3 kernel, most of the impulse noise is removed.

The resulting image appears smoother and more natural.

This occurs because the median operation replaces extreme pixel values with the median of their local neighborhood, preventing isolated noisy pixels from having a significant influence on the output.

### Visual Analysis

The results demonstrate several important observations:

- Most of the scattered black and white noise pixels have been removed.
- The main edges of the rose and its important visual details are largely preserved.
- Compared with averaging filters, median filtering introduces less noticeable blurring around object boundaries.
- A small amount of smoothing can still be observed in the texture of the petals and the background due to the 3×3 kernel.

Overall, the slight reduction in fine details is relatively insignificant compared with the amount of noise removed.

## Conclusion

Median filtering is an effective technique for removing impulse noise, particularly Salt-and-Pepper noise.

In this experiment, applying a 3×3 median filter successfully removes most of the unwanted noise while preserving the main edges and structures of the rose.

Although some minor smoothing occurs in fine image textures, the overall visual quality improves considerably.

Therefore, median filtering is a suitable choice for images affected by impulse noise, especially when preserving important edges is also a priority.

## Technologies Used

- **Python 3** — Main programming language.
- **OpenCV (`cv2`)** — Image loading, median filtering, and image visualization.

## Requirements

Install OpenCV using pip:

```bash
pip install opencv-python
```

## How to Run

1. Make sure Python and OpenCV are installed.
2. Place `Q3.jpg` in the same directory as the Python script.
3. Update the image path if necessary.
4. Run the program:

```bash
python "median filter.py"
```

Two image windows will appear, displaying the original and filtered images.

Press any key to close the windows.

## Output

The program displays two images:

| Output Window | Description |
|---|---|
| `Original` | The original image containing Salt-and-Pepper noise. |
| `Median Filter` | The filtered image after applying a 3×3 median filter. |

The output allows direct visual comparison of the noise reduction performance and the preservation of image details.

## Project Structure

```text
Q3/
│
├── median filter.py
├── Q3.jpg
└── README.md
```

## Author

**Negar Alimohammadian**

- GitHub: [@negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)

---

*Part of the Computer Vision Mini Projects collection — University Coursework.*
