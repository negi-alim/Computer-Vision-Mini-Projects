# Q2 — Gamma Correction and Contrast Stretching

## Problem Statement

**Part A: Gamma Transformation**

Select a low-contrast image and improve its visual quality using gamma transformation.

Choose three different gamma values, apply the transformation to the image, and compare the resulting images.

**Part B: Contrast Stretching**

Apply contrast stretching to the selected image, examine the resulting image, and compare its performance with gamma transformation.

## Project Overview

This project explores two fundamental image enhancement techniques: **Gamma Correction** and **Contrast Stretching**.

A low-contrast grayscale image is used as the input to investigate how different intensity transformation methods affect image brightness, contrast, and visual details.

The project consists of two separate implementations:

- Applying gamma correction using three different gamma values.
- Implementing contrast stretching to expand the intensity range of the original image.

The resulting images are displayed and compared to evaluate the effectiveness of each technique.

## Input Image

| Image File | Description |
|---|---|
| `low_contrast.png` | The original low-contrast grayscale image used as the input for both enhancement techniques. |

The same input image is used in both parts of the project to ensure a consistent comparison.

## Part A — Gamma Transformation

### Implementation

**Source File:** `Gamma.py` *(suggested filename)*

The gamma transformation is implemented using Python, OpenCV, NumPy, and Matplotlib.

The transformation is defined as:

\[
s = c \cdot r^\gamma
\]

where:

- \(r\) represents the normalized input pixel intensity.
- \(s\) represents the output pixel intensity.
- \(\gamma\) is the gamma correction parameter.
- \(c\) is a scaling constant, set to 1 in this implementation.

### Processing Steps

1. Load the input image in grayscale format using OpenCV.
2. Check whether the image has been loaded successfully.
3. Display basic image information, including dimensions, data type, minimum intensity, maximum intensity, and mean intensity.
4. Normalize pixel values to the range [0, 1].
5. Apply gamma transformation using three different values:

   - \(\gamma = 0.5\)
   - \(\gamma = 1.5\)
   - \(\gamma = 2.5\)

6. Convert the transformed images back to 8-bit grayscale format.
7. Store the results and calculate their mean, minimum, and maximum intensity values.
8. Display the original image alongside the three gamma-corrected versions.

### Results and Analysis

The comparison of the three gamma values shows that changing the gamma parameter mainly affects the brightness distribution of the image.

**Gamma = 0.5**

The image becomes brighter. However, its overall contrast remains relatively low, and some details in brighter regions become less distinguishable.

**Gamma = 1.5**

The output does not differ significantly from the original image, and only minor changes in brightness are observed.

**Gamma = 2.5**

The image becomes darker, making darker regions more prominent. However, some details in these regions become less visible.

### Conclusion of Part A

Although gamma transformation changes the brightness of the image, it does not provide a significant improvement in contrast or overall visual quality in this particular example.

Instead, its main effect is redistributing pixel intensity values toward brighter or darker levels.

Therefore, gamma correction alone is not particularly effective for improving the contrast of the selected image.

## Part B — Contrast Stretching

### Implementation

**Source File:** `Contrast_Stretching.py` *(suggested filename)*

Contrast stretching is implemented using NumPy for pixel intensity manipulation and Matplotlib for visualization.

The technique expands the original intensity range to the full grayscale range of 0 to 255.

The transformation is defined as:

\[
s = \frac{r-r_{\min}}{r_{\max}-r_{\min}} \times 255
\]

where:

- \(r\) is the original pixel intensity.
- \(r_{\min}\) is the minimum intensity in the original image.
- \(r_{\max}\) is the maximum intensity in the original image.
- \(s\) is the resulting pixel intensity.

### Processing Steps

1. Load the original image in grayscale format.
2. Verify that the image has been loaded successfully.
3. Calculate the minimum, maximum, and mean intensity values.
4. Identify the minimum and maximum pixel intensities.
5. Apply linear contrast stretching to map the original intensity range to [0, 255].
6. Convert the resulting image to an 8-bit unsigned integer format.
7. Calculate the intensity statistics of the enhanced image.
8. Display the original and contrast-stretched images side by side.

### Results and Analysis

Contrast stretching significantly improves the visual appearance of the selected low-contrast image.

By expanding the grayscale intensity range, this technique increases the difference between darker and brighter regions.

As a result, image details become clearer and easier to distinguish.

Compared with gamma transformation, contrast stretching provides a more noticeable improvement in the overall contrast of this particular image.

## Comparison: Gamma Transformation vs. Contrast Stretching

The two techniques produce different effects on the original image.

| Aspect | Gamma Transformation | Contrast Stretching |
|---|---|---|
| Main Purpose | Adjusting intensity distribution and brightness | Expanding the intensity range |
| Effect on Brightness | Can brighten or darken the image | Depends on the original intensity range |
| Contrast Improvement | Limited in this example | Significant in this example |
| Visual Result | Mainly changes overall brightness | Improves visibility of image details |

### Overall Comparison

Compared with gamma transformation, contrast stretching performs considerably better in enhancing the selected low-contrast image.

It expands the grayscale intensity range and increases the difference between bright and dark regions, making image details more visible and distinguishable.

Gamma transformation, on the other hand, mainly changes image brightness and does not produce a substantial improvement in contrast in this example.

Therefore, contrast stretching is a more suitable and effective technique for enhancing the contrast of the selected image, while gamma transformation alone is not an ideal solution for this particular case.

## Output

The project generates two sets of visual results.

**Gamma Transformation Output:**

A single figure containing four images:

- Original grayscale image.
- Gamma-corrected image with \(\gamma = 0.5\).
- Gamma-corrected image with \(\gamma = 1.5\).
- Gamma-corrected image with \(\gamma = 2.5\).

**Contrast Stretching Output:**

A figure containing two images:

- Original grayscale image.
- Contrast-stretched image.

The program also prints image statistics, including minimum intensity, maximum intensity, mean intensity, image dimensions, and data type, allowing numerical comparison of the original and enhanced images.

## Technologies Used

- **Python 3** — Main programming language.
- **OpenCV (`cv2`)** — Loading grayscale images.
- **NumPy** — Numerical operations and pixel intensity transformations.
- **Matplotlib** — Displaying and comparing images.

## Requirements

Install the required libraries:

```bash
pip install opencv-python numpy matplotlib
```

## How to Run

Make sure the input image is placed in the project directory and update the image path in both scripts if necessary.

Run the gamma transformation implementation:

```bash
python Gamma.py
```

Run the contrast stretching implementation:

```bash
python Contrast_Stretching.py
```

## Author

**Negar Alimohammadian**

- GitHub: [@negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)

---

*Part of the Computer Vision Mini Projects collection — University Coursework.*
