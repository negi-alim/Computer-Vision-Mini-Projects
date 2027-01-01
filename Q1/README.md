# Q1 — Image Histogram Analysis

## Problem Statement

**Part A:**

Generate image histograms for several similar images with different brightness levels, as well as images with different patterns and textures.

By examining the generated histograms, discuss the advantages and disadvantages of using image histograms as image features.

## Project Overview

This project explores image histograms as a basic image representation and feature extraction technique.

Histograms are generated for six grayscale images representing different brightness levels, patterns, and textures. The relationship between each image's visual appearance and its corresponding intensity distribution is then examined.

The main objective is to understand how histograms represent image intensity information and evaluate their effectiveness as image features.

## Input Images

The project uses six input images, organized into three categories:

| Image File | Description |
|---|---|
| `dark.jpg` | A dark image used to examine the distribution of low-intensity pixels. |
| `bright.jpg` | A bright image used to examine the distribution of high-intensity pixels. |
| `texture1.jpg` | A texture image representing one type of visual pattern. |
| `texture2.jpg` | Another texture image used for comparison. |
| `pattern1.jpg` | An image containing a specific visual pattern. |
| `pattern2.jpg` | Another pattern image with a different intensity distribution. |

These images allow the comparison of histogram characteristics across different brightness levels and visual patterns.

## Implementation

**Source File:** `Q1.py`

The program is implemented in Python using OpenCV and Matplotlib.

### Processing Steps

1. **Loading Input Images**

   Six image paths are stored in a list. Each image is loaded in grayscale mode using OpenCV's `cv2.imread()` function.

2. **Histogram Calculation**

   The `cv2.calcHist()` function calculates the intensity histogram of each image.

   The histogram contains 256 bins, representing grayscale intensity values from 0 to 255.

3. **Visualization**

   Matplotlib is used to display each image alongside its corresponding histogram.

   The visualization includes:
   - The original grayscale image.
   - Its corresponding intensity histogram.
   - Gray-level values on the horizontal axis.
   - Pixel counts on the vertical axis.

4. **Displaying Results**

   Each image and its histogram are displayed together in a separate figure, making visual comparison easier.

## Results and Analysis

### 1. Dark Image

In a dark image, most pixels have low intensity values. Therefore, its histogram is generally concentrated toward the left side of the intensity range.

If the image is excessively dark and the histogram is heavily concentrated near the left boundary, some details in shadow regions may become difficult to distinguish or may be lost due to intensity clipping.

### 2. Bright Image

In contrast to a dark image, most pixels in a bright image have high intensity values. Consequently, its histogram generally shifts toward the right side.

If too many pixels accumulate near the right boundary, details in bright regions may be lost due to overexposure or intensity saturation.

### 3. Images with Different Patterns and Textures

Images with different patterns and textures can produce different histogram distributions.

In general, relatively uniform textures tend to have more concentrated and simpler histograms, whereas more complex textures may produce wider or multimodal distributions because their pixel intensity values are more diverse.

However, histogram shape alone does not fully describe the spatial arrangement or complexity of image textures.

## Advantages of Using Image Histograms as Features

- **Simple Extraction:** Histograms are easy to calculate and require relatively little computational effort.
- **Intensity Information:** They provide a general representation of pixel intensity distribution and can indicate the overall brightness and contrast of an image.
- **Partial Invariance to Object Position:** Since histograms do not depend on the spatial coordinates of pixels, moving an object within an image often does not significantly change its overall histogram.
- **Basic Image Classification:** They can help distinguish images with different brightness levels or intensity distributions.
- **Image Retrieval:** Histograms can be used as simple features in preliminary image retrieval and classification applications.

## Disadvantages of Using Image Histograms as Features

- **Lack of Spatial Information:** Histograms do not consider the positions of pixels. As a result, two visually different images may have identical or very similar histograms.
- **Weak Structural Representation:** They cannot directly describe object shapes, edges, or spatial relationships between image regions.
- **Sensitivity to Illumination:** Changes in lighting conditions can significantly shift the intensity distribution and affect histogram-based comparisons.
- **Limited Descriptive Capability:** A histogram represents the overall intensity distribution but does not provide sufficient information for accurate image content recognition on its own.

Therefore, histograms are generally more effective when combined with other image features, such as edges, texture descriptors, and shape information.

## Conclusion

This project demonstrates that image histograms provide a simple and computationally efficient way to analyze the distribution of pixel intensities.

They are useful for examining brightness, contrast, and general intensity patterns. However, their main limitation is the lack of spatial information, which makes them insufficient for describing the complete visual content of an image.

Consequently, although histograms can serve as useful basic image features, combining them with other visual descriptors can provide a more reliable representation for image analysis and recognition tasks.

## Technologies Used

- **Python 3**
- **OpenCV (`cv2`)** — Image loading and histogram calculation.
- **Matplotlib** — Image and histogram visualization.

## Requirements

Install the required libraries using pip:

```bash
pip install opencv-python matplotlib
```

## How to Run

1. Make sure Python and the required libraries are installed.
2. Place all six input images in the project directory.
3. Update the image paths in `Q1.py` if necessary.
4. Run the script:

```bash
python Q1.py
```

## Output

The program generates six separate visualization figures.

Each figure contains:

- The corresponding grayscale input image.
- Its 256-bin intensity histogram.

The generated visualizations allow direct comparison of intensity distributions across dark, bright, textured, and patterned images.

## Author

**Negar Alimohammadian**

- GitHub: [@negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)

---

*Part of the Computer Vision Mini Projects collection — University Coursework.*
