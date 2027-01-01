# Computer Vision Mini Projects

A collection of 10 Python-based mini projects developed as part of a university course in **Computer Vision**.

This repository explores fundamental image processing and computer vision concepts through practical implementations, including image enhancement, histogram analysis, spatial filtering, convolution, and image sharpening.

Each project is organized in a separate folder (`Q1` to `Q10`) containing its corresponding source code, image files, and an individual README documenting the project.

## Project Overview

The main objective of this collection is to gain practical experience with fundamental computer vision techniques and understand how different image processing operations affect visual information.

The projects cover the following topics:

- Image histograms and intensity distributions
- Gamma transformation and contrast stretching
- Median filtering and noise reduction
- Histogram matching
- Histogram equalization
- Low-pass and high-pass filtering
- Image convolution and padding techniques
- Sliding window-based image analysis
- Histogram stretching and clipping
- Image sharpening and blurring

## Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical computations and matrix operations |
| OpenCV | Image processing and computer vision operations |
| Matplotlib | Image visualization and histogram plotting |

*The exact libraries used may vary between individual projects.*

## Mini Projects

### Q1 — Image Histogram Analysis

**Topics:** Image Histograms, Intensity Distribution, Image Features

- Generates and visualizes histograms for multiple images.
- Examines images with similar visual content but different brightness levels.
- Analyzes images with different intensity patterns.
- Explores the relationship between pixel intensity distributions and image characteristics.

### Q2 — Gamma Correction and Contrast Stretching

**Topics:** Point Transformations, Gamma Correction, Contrast Enhancement

- Implements gamma correction on a low-contrast image.
- Applies multiple gamma values to examine their effects on image brightness and contrast.
- Implements contrast stretching to improve the distribution of pixel intensities.
- Compares the visual results of different enhancement techniques.

### Q3 — Median Filtering

**Topics:** Spatial Filtering, Median Filter, Noise Reduction

- Applies median filtering to an input image.
- Explores the use of neighborhood-based filtering for image noise reduction.
- Examines how median filtering affects image details and local structures.

### Q4 — Histogram Matching

**Topics:** Histogram Matching, Cumulative Distribution Function (CDF), Intensity Mapping

- Implements histogram matching between a source image and a reference image.
- Reads the input images in grayscale format.
- Calculates histogram-based intensity distributions.
- Uses cumulative distribution functions to establish intensity mappings.
- Implements the matching process without relying on built-in histogram matching functions.

### Q5 — Histogram Equalization

**Topics:** Histogram Equalization, Image Enhancement, Contrast Improvement

- Applies histogram equalization to a chest X-ray image.
- Examines the effect of intensity redistribution on image contrast.
- Applies brightness adjustment before histogram equalization.
- Compares the enhancement results for original and modified images.
- Explores the application of histogram equalization to additional images.

### Q6 — Low-Pass and High-Pass Filtering

**Topics:** Frequency-Based Filtering, Low-Pass Filters, High-Pass Filters

- Applies low-pass filtering to images.
- Applies high-pass filtering to images.
- Examines the differences between smoothing and detail enhancement.
- Visualizes and compares the effects of both filtering approaches on different images.

### Q7 — Image Convolution and Padding

**Topics:** Convolution, Zero Padding, Border Reflection

- Explores image convolution using a predefined filter kernel.
- Examines zero-padding as a boundary-handling technique.
- Implements convolution with zero-padding.
- Studies border reflection as an alternative boundary-handling approach.
- Compares the effects of different padding strategies on convolution results.

### Q8 — Sliding Window-Based Image Analysis

**Topics:** Sliding Window, Local Pixel Analysis, Image Inspection

- Implements a sliding window mechanism for examining image regions.
- Analyzes neighboring pixels within a configurable window.
- Allows the user to adjust the window dimensions.
- Supports configurable window movement steps.
- Uses local image analysis to identify regions that may require restoration.

### Q9 — Histogram Stretching and Clipping

**Topics:** Contrast Enhancement, Histogram Stretching, Histogram Clipping

- Applies histogram stretching to selected images.
- Examines the redistribution of pixel intensities.
- Compares histogram stretching with histogram equalization.
- Explores histogram clipping as a technique for addressing potential limitations of contrast stretching.

### Q10 — Image Sharpening and Blurring

**Topics:** Image Enhancement, Sharpening, Smoothing

- Applies image sharpening techniques to enhance details and edges.
- Applies blurring techniques to create smoother images.
- Examines the visual differences between sharpened and blurred images.
- Explores spatial filtering techniques for controlling image detail and smoothness.

## Individual Project Documentation

Each question folder (`Q1` to `Q10`) contains its own `README.md` file.

These individual documentation files include:

- The English version of the corresponding project question.
- The implemented solution and approach.
- An overview of the source code and its main operations.
- Relevant explanations of the image processing techniques.

For more detailed information about a specific project, refer to the README file inside its corresponding folder.

## Additional Documentation

Two separate Persian PDF documents are included in the root directory:

| File | Description |
|---|---|
| `Mini-Projects-Questions.pdf` | Original mini-project questions in Persian |
| `Mini-Projects-Answers.pdf` | Written answers and explanations in Persian |

These documents provide the original assignment instructions and their accompanying written explanations.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/negi-alim/Computer-Vision-Mini-Projects.git
```

### 2. Navigate to the Project Directory

```bash
cd Computer-Vision-Mini-Projects
```

### 3. Install Dependencies

Install the commonly used Python libraries:

```bash
pip install numpy opencv-python matplotlib
```

Depending on the individual project, additional dependencies may be required.

### 4. Run a Project

Navigate to the desired question folder and execute its Python source file.

For example:

```bash
cd Q1
python main.py
```

*Replace `main.py` with the actual Python filename in the selected folder.*

## Learning Outcomes

Through these mini projects, the following concepts and practical skills are explored:

- Understanding image intensity distributions and histogram-based analysis.
- Applying point transformations for image enhancement.
- Using spatial filters for noise reduction and image smoothing.
- Implementing histogram-based enhancement and matching techniques.
- Understanding convolution and image boundary-handling methods.
- Performing local image analysis using sliding windows.
- Applying sharpening and blurring operations.
- Working with image data and numerical operations in Python.

## Academic Context

This repository contains practical programming assignments developed as part of a university-level **Computer Vision course**.

The projects were designed to apply theoretical image processing concepts through Python programming and experimentation with different images and processing techniques.

## Author

**Negar Alimohammadian**

- GitHub: [@negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)

---

*An academic collection of Python-based computer vision and image processing mini projects.*
