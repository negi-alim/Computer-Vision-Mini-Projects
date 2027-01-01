# Q5 – Histogram Equalization and Brightness Adjustment

## Problem Statement

**A)** Apply histogram equalization to the chest X-ray image `Q5` and report the results.

**B)** Using image processing operations, make the original image slightly darker, then apply histogram equalization again and compare the results.

Whenever possible, repeat these operations with other images as well.

## Project Description

This project explores the effect of histogram equalization on grayscale images and investigates how changing image brightness before equalization affects the final result.

Two images are used in this experiment:

- A chest X-ray image (`Q5.jfif`).
- An additional example image (`another_example.jpg`).

The experiment consists of two parts:

1. Applying histogram equalization directly to the original images.
2. Reducing the brightness of the original images and then applying histogram equalization.

The results of both approaches are displayed and compared.

## Input Images

| File | Description |
|---|---|
| `Q5.jfif` | The original chest X-ray image used in the experiment. |
| `another_example.jpg` | An additional image used to test the effect of histogram equalization on another example. |

Both images are loaded in grayscale mode using `cv2.IMREAD_GRAYSCALE`, so the operations are performed on pixel intensity values rather than color channels.

## Part A – Applying Histogram Equalization

### Code File

`A.py`

### Code Explanation

The first script applies histogram equalization directly to the original images.

The implementation consists of the following steps:

1. **Loading the images:** Both input images are read in grayscale mode using OpenCV.
2. **Checking image loading:** The script checks whether both images were loaded successfully. If either image is missing or cannot be read, a `FileNotFoundError` is raised.
3. **Applying histogram equalization:** The `cv2.equalizeHist()` function is applied separately to each image. This operation redistributes pixel intensity values to improve image contrast.
4. **Calculating image statistics:** The mean intensity of each original image and its equalized version is calculated using `np.mean()`. These values provide a basic numerical comparison.
5. **Displaying the results:** Matplotlib is used to display the original and equalized versions of both images in a 2×2 layout.

### Output

**Output file:** `Figure_1.png`

The figure contains four images:

- Original chest X-ray image.
- Equalized chest X-ray image.
- Original additional example image.
- Equalized additional example image.

### Result Analysis

After applying histogram equalization to the chest X-ray image, its contrast increases and the distribution of brightness values spreads over a wider range.

As a result, details in different regions of the image become more visible, and the boundaries between anatomical structures appear clearer.

The operation increases the differences between brighter and darker regions. Areas that originally had low contrast become easier to distinguish.

Overall, histogram equalization improves the visual appearance of the image and makes observing its details easier for analysis and interpretation.

## Part B – Darkening the Images Before Histogram Equalization

### Code File

`B.py`

### Code Explanation

The second script investigates how histogram equalization behaves when the original images are darkened before the operation.

The implementation follows these steps:

1. **Loading the images:** The same two grayscale images are loaded.
2. **Checking image loading:** The script verifies that both images have been loaded successfully.
3. **Reducing brightness:** The `cv2.convertScaleAbs()` function is used with `alpha=1.0` and `beta=-40` to reduce the brightness of both images.

   The transformation is:

   \[
   I_{\text{dark}} = |1.0 \times I - 40|
   \]

   The resulting values are converted to 8-bit unsigned integers.

4. **Applying histogram equalization:** The `cv2.equalizeHist()` function is applied to each darkened image.
5. **Displaying the results:** Matplotlib displays the original, darkened, and equalized-after-darkening versions of both images in a 3×2 layout.

### Output

**Output file:** `Figure_2.png`

The figure contains six images:

- Original chest X-ray image.
- Original additional example image.
- Darkened chest X-ray image.
- Darkened additional example image.
- Equalized chest X-ray image after darkening.
- Equalized additional example image after darkening.

## Comparison and Analysis

The two approaches produce different results:

### Part A – Direct Histogram Equalization

In the first approach, histogram equalization is applied directly to the original images. This increases contrast and improves the visibility of image details.

### Part B – Darkening Followed by Histogram Equalization

In the second approach, the images are first darkened and then histogram equalization is applied.

Although histogram equalization compensates for much of the initial brightness reduction and increases contrast again, the final results are not completely identical to those obtained in Part A.

The initial darkening changes the intensity distribution and may reduce or remove some image information, particularly when pixel values are clipped at the lower intensity limit. Histogram equalization then operates on this modified distribution.

As a result, some regions may exhibit stronger contrast and a less natural appearance.

In contrast, directly applying histogram equalization to the original images preserves a more balanced visual appearance while improving contrast and displaying details more effectively.

### Conclusion

For the images used in this experiment, applying histogram equalization directly to the original images produces more balanced and natural-looking results than darkening the images before equalization.

This experiment demonstrates that preprocessing operations such as brightness adjustment can affect the final result of histogram equalization. Therefore, the order of image processing operations is an important factor in image enhancement.

## Technologies Used

- **Python**
- **OpenCV (`cv2`)** – Image loading, brightness adjustment, and histogram equalization.
- **NumPy** – Calculating mean intensity values and handling numerical operations.
- **Matplotlib** – Displaying and comparing the original and processed images.

## How to Run

### 1. Install the Required Libraries

```bash
pip install opencv-python numpy matplotlib
```

### 2. Project Structure

```text
Q5/
│
├── A.py
├── B.py
├── Q5.jfif
├── another_example.jpg
├── Figure_1.png
├── Figure_2.png
└── README.md
```

### 3. Run Part A

```bash
python A.py
```

### 4. Run Part B

```bash
python B.py
```

Make sure both input images are located in the same directory as the Python scripts, or update the image paths in the code accordingly.

**Note:** The scripts display the results using Matplotlib. The output figures must be saved separately if you want to include them as image files in the repository.

## Author

**Negar Alimohammadian**

- GitHub: [negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)
