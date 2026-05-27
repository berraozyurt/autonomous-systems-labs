#BERRA NUR OZYURT AUTONOMOUS SYSTEMS LAB10
#EXERCISE 1 - Loading and Displaying Image

from pathlib import Path
import cv2
import matplotlib.pyplot as plt

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
image_path = BASE_DIR / "sample_image" / "motor01.jpeg"


image = cv2.imread(str(image_path))

if image is None:
    print("Error: Image could not be loaded. Please check the file path.")
else:
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

    plt.imshow(image_rgb)
    plt.title("Original Image")
    plt.axis("off")
    plt.show()

    print("Image dimensions:", image.shape)
    print("Height:", image.shape[0])
    print("Width:", image.shape[1])
    print("Number of channels:", image.shape[2])
    print("Data type:", image.dtype)


#Exercise 2 - Basic Image Processing
if image is not None:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    resized_image = cv2.resize(gray_image, (300, 300))
    blurred_image = cv2.GaussianBlur(resized_image, (5, 5), 0)
    edges = cv2.Canny(blurred_image, 100, 200)
    
    plt.figure(figsize=(10, 8))
    plt.subplot(2, 2, 1)
    plt.imshow(gray_image, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")

    plt.subplot(2, 2, 2)
    plt.imshow(resized_image, cmap="gray")
    plt.title("Resized Image")
    plt.axis("off")

    plt.subplot(2, 2, 3)
    plt.imshow(blurred_image, cmap="gray")
    plt.title("Gaussian Blur")
    plt.axis("off")

    plt.subplot(2, 2, 4)
    plt.imshow(edges, cmap="gray")
    plt.title("Canny Edge Detection")
    plt.axis("off")

    plt.tight_layout()
    plt.savefig(ASSETS_DIR / "preprocessing_results.png", dpi=300)
    plt.show()

#Exercise3 - Image Features
if image is not None:
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    histogram = cv2.calcHist([gray_image], [0], None, [256], [0, 256])
    mean_pixel_value = gray_image.mean()
    std_pixel_value = gray_image.std()

    print("\nExercise 3: Image Features")
    print("Mean pixel value:", mean_pixel_value)
    print("Standard deviation of pixel intensities:", std_pixel_value)

    plt.figure(figsize=(8, 5))
    plt.plot(histogram)
    plt.title("Pixel Intensity Histogram")
    plt.xlabel("Pixel Intensity Value")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 256])
    plt.grid(True)
    plt.show()