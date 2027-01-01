# Q9 – Contrast Stretching and Histogram Clipping

## Problem Statement

**A)** Apply histogram stretching to the images used in Question 5. Compare the results with those obtained in Question 5 using histogram equalization.

**B)** What potential problem in histogram stretching can histogram clipping solve?

## Project Description

This project explores **Contrast Stretching** as an image enhancement technique and compares its results with histogram equalization.

Two grayscale images are used in this experiment. Contrast stretching is applied to both images to expand their intensity ranges and improve their visual contrast.

The results are then compared with the histogram equalization outputs from Question 5 to examine the differences between these two enhancement techniques.

## Input Images

The project uses the same two images from Question 5:

| File | Description |
|---|---|
| `1.png` | The first medical image used to examine the effects of contrast stretching. |
| `2.png` | The second medical image, containing a lateral skull X-ray, used to compare the enhancement results. |

Both images are loaded in grayscale mode using OpenCV.

## Part A – Applying Contrast Stretching

### Code File

`Q9.py`

### Code Explanation

The Python script applies contrast stretching to both input images using NumPy and OpenCV.

The implementation consists of the following steps:

### 1. Loading the Images

Both images are loaded in grayscale mode using `cv2.imread()` with `cv2.IMREAD_GRAYSCALE`.

The script checks whether both images have been loaded successfully. If either image cannot be found or read, a `FileNotFoundError` is raised.

### 2. Displaying Image Information

Before applying contrast stretching, the program calculates and prints several basic image properties:

- Image dimensions (`Shape`).
- Data type (`Data Type`).
- Minimum intensity value.
- Maximum intensity value.
- Mean intensity value.

These values provide information about the original intensity distribution of each image.

### 3. Applying Contrast Stretching

The minimum and maximum intensity values of each image are calculated separately using `np.min()` and `np.max()`.

The intensity values are then linearly mapped to the full grayscale range from 0 to 255.

The transformation is:

\[
I_{\text{stretched}} =
\frac{I-r_{\min}}{r_{\max}-r_{\min}}
\times 255
\]

Where:

- \(I\) is the original pixel intensity.
- \(r_{\min}\) is the minimum intensity in the original image.
- \(r_{\max}\) is the maximum intensity in the original image.
- \(I_{\text{stretched}}\) is the resulting intensity value.

The transformed images are converted to `uint8` format to represent standard 8-bit grayscale images.

This operation expands the original intensity range and increases the contrast between darker and brighter regions.

### 4. Displaying the Updated Image Statistics

After contrast stretching, the program calculates and prints the minimum, maximum, and mean intensity values of both processed images.

This makes it possible to compare the intensity ranges before and after the operation.

### 5. Displaying the Results

Matplotlib is used to display the original and contrast-stretched versions of both images in a 2×2 layout.

This allows direct visual comparison of the results.

## Output

The script displays four images in a single figure:

| Position | Displayed Image |
|---|---|
| 1 | Original first medical image |
| 2 | First image after contrast stretching |
| 3 | Original lateral skull X-ray image |
| 4 | Second image after contrast stretching |

The program also prints the image properties and intensity statistics before and after processing in the console.

**Note:** The current script displays the results using Matplotlib but does not automatically save the output figure.

## Comparison with Question 5 – Histogram Equalization

Comparing the results of the two methods shows that both techniques improve the contrast of the X-ray images, but their intensity transformations have different effects.

### Contrast Stretching

In contrast stretching, the intensity range of the image is expanded to cover the full displayable range.

As a result, image contrast increases in a relatively mild and controlled manner. This method improves the distinction between bright and dark regions while largely preserving the natural appearance of the images.

Anatomical structures remain visible without excessive changes in their intensity distribution.

### Histogram Equalization

In contrast, histogram equalization has a stronger effect on the intensity distribution and increases contrast more aggressively.

In the equalized images, some details and boundaries become more prominent. However, certain regions may appear less natural because the differences in brightness have been enhanced excessively.

This effect is particularly noticeable in the lateral skull X-ray image, where the background and some boundaries undergo stronger intensity changes compared with the contrast-stretched version.

### Overall Comparison

The two techniques have different advantages:

- **Contrast Stretching:** Provides a more moderate and controlled increase in contrast while largely preserving the natural appearance of the image.
- **Histogram Equalization:** Produces a stronger contrast enhancement and can make certain details more prominent, but may also cause some regions to look unnatural.

Overall, if the goal is to improve contrast while maintaining a natural appearance, contrast stretching is a more suitable choice.

However, if stronger contrast enhancement and greater visibility of certain details are required, histogram equalization may provide more noticeable results.

For the images used in this experiment, contrast stretching produces more visually balanced results, while histogram equalization creates stronger contrast but may exaggerate brightness and darkness in some regions.

## Part B – Histogram Clipping

### The Problem Addressed by Histogram Clipping

Histogram clipping addresses one of the common limitations of basic contrast stretching.

In standard contrast stretching, the minimum and maximum pixel intensity values determine the mapping range.

If a small number of pixels have extremely low or extremely high intensity values (outliers), they may determine the minimum and maximum values used for stretching.

Consequently, most pixels may not be distributed effectively across the full intensity range from 0 to 255, resulting in less contrast improvement than expected.

**Histogram Clipping** reduces the influence of these outlier values by ignoring a small percentage of pixels at the lower and upper ends of the histogram before performing contrast stretching.

The new intensity range is then used for the stretching operation.

This allows the main portion of the image's intensity distribution to occupy a wider range, improving contrast more effectively.

In summary, histogram clipping helps prevent a small number of extreme pixel values from limiting the contrast enhancement of the majority of the image.

## Technologies Used

- **Python**
- **OpenCV (`cv2`)** – Loading grayscale images.
- **NumPy** – Calculating image statistics and performing contrast stretching.
- **Matplotlib** – Displaying and comparing the original and processed images.

## How to Run

### 1. Install the Required Libraries

```bash
pip install opencv-python numpy matplotlib
```

### 2. Project Structure

```text
Q9/
│
├── Q9.py
├── 1.png
├── 2.png
└── README.md
```

### 3. Run the Script

```bash
python Q9.py
```

Make sure both input images are located in the same directory as the Python script, or update the image paths in the code accordingly.

## Author

**Negar Alimohammadian**

- GitHub: [negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)
