# Q4 – Histogram Matching Without Built-in Functions

## Problem Statement

In some image processing tasks, it is necessary to make the histogram of an input image similar to the histogram of another image or a predefined histogram. This process is known as **Histogram Matching**.

To perform histogram matching, the histogram equalization function of the input image is used, and the inverse of the histogram equalization function of the reference image is applied to it.

For the images `Q4.jpg` and `Q4_ref.jpg`, implement the histogram matching algorithm **without using built-in histogram matching functions**. Both input images must be read as single-channel (grayscale) images.

## Project Description

The goal of this project is to implement histogram matching manually using Python and NumPy, without relying on OpenCV's built-in histogram matching functionality.

The algorithm adjusts the intensity distribution of the input image so that its histogram becomes as similar as possible to that of the reference image.

## Input Images

The project uses two grayscale images:

| File | Description |
|---|---|
| `Q4.jpg` | The input image whose histogram will be modified. |
| `Q4_ref.jpg` | The reference image whose histogram is used as the target distribution. |

Both images are loaded in grayscale mode, meaning that only pixel intensity values are processed. Each pixel has an intensity value between 0 and 255.

## Code Explanation

The Python script `Histogram Matching(without opencv).py` implements the histogram matching algorithm through the following steps:

### 1. Loading the Images

Both images are loaded in grayscale mode using OpenCV. This ensures that the algorithm operates on a single intensity channel rather than processing separate color channels.

### 2. Histogram Calculation

Two arrays of 256 elements are initialized to store the histograms of the input and reference images.

The code manually iterates through every pixel of each image and counts how many times each intensity value occurs. This produces the intensity distributions of both images without using a built-in histogram calculation function.

### 3. Histogram Normalization

Both histograms are normalized by dividing each intensity frequency by the total number of pixels in the corresponding image.

After normalization, the sum of each histogram becomes 1. Therefore, the histogram values represent the probability of each intensity level rather than the raw number of occurrences.

### 4. Cumulative Distribution Function (CDF)

The cumulative distribution function is calculated for both normalized histograms using `np.cumsum()`.

The CDF represents the cumulative proportion of pixels whose intensity values are less than or equal to each intensity level.

### 5. Creating the Mapping

A mapping array is created to associate every input intensity level with an intensity level in the reference image.

For each input intensity value, the algorithm compares its CDF value with all CDF values of the reference image. It then selects the reference intensity whose CDF value has the smallest absolute difference.

This mapping makes the cumulative intensity distributions of the two images as similar as possible.

### 6. Applying the Mapping

The mapping is applied to every pixel of the input image.

Each original pixel intensity is replaced with its corresponding mapped intensity value. The resulting image has an intensity distribution that approximates the reference image's histogram.

### 7. Displaying the Results

The script displays three windows:

- **Input:** The original grayscale input image.
- **Reference:** The grayscale reference image.
- **Matched:** The input image after histogram matching.

The windows remain open until a key is pressed.

## Theoretical Explanation and Analysis

The main goal of this code is to match the histogram of an input image with that of a reference image.

First, both images are loaded as single-channel grayscale images so that only pixel brightness values are processed and the complexity of color information is eliminated. An intensity range from 0 to 255 is then considered, representing all possible grayscale values.

Next, the histograms of both images are calculated by manually iterating through all pixels and counting the occurrences of each intensity level. The result consists of two arrays representing the intensity distributions of the input and reference images.

The histograms are then normalized so that, instead of representing the number of pixels, their values represent the probability of each intensity level occurring. This makes the sum of each histogram equal to 1 and allows the distributions to be analyzed statistically.

After normalization, the cumulative distribution function (CDF) is calculated for both images. The CDF indicates the cumulative proportion of pixels up to each intensity level.

In the next step, a mapping between the intensity levels of the input and reference images is created. For each intensity level in the input image, the algorithm selects the intensity level in the reference image whose CDF value is closest to the corresponding input CDF value. This brings the two images' intensity distributions closer together.

Finally, the mapping is applied to the input image, replacing each pixel's original intensity with its mapped value.

The final output is an image whose histogram is expected to be similar to that of the reference image, while the overall spatial arrangement and structure of the input image are retained.

## Output

The program displays the original input image, the reference image, and the histogram-matched result.

The matched image has adjusted brightness and intensity distribution to resemble the reference image. Although the pixel intensity values change, the original spatial structure of the input image is retained because the algorithm modifies intensity values rather than rearranging pixel positions.

**Note:** The current implementation displays the result but does not save it as an image file.

## Technologies Used

- **Python**
- **OpenCV (`cv2`)** – Loading and displaying images.
- **NumPy** – Array operations, histogram normalization, cumulative distribution calculation, and intensity mapping.
- **Manual implementation** – Histogram calculation and histogram matching logic.

## How to Run

### 1. Install the Required Libraries

```bash
pip install opencv-python numpy
```

### 2. Project Structure

```text
Q4/
│
├── Histogram Matching(without opencv).py
├── Q4.jpg
├── Q4_ref.jpg
└── README.md
```

### 3. Run the Script

```bash
python "Histogram Matching(without opencv).py"
```

Make sure both input images are located in the same directory as the Python script, or update the image paths in the code accordingly.

## Author

**Negar Alimohammadian**

- GitHub: [negi-alim](https://github.com/negi-alim)
- LinkedIn: [Negar Alimohammadian](https://linkedin.com/in/negar-alimohammadian-90a4b732b)
