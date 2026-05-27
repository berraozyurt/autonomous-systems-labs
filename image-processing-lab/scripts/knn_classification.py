from pathlib import Path

import cv2
import matplotlib.pyplot as plt
import numpy as np
from sklearn.metrics import ConfusionMatrixDisplay, accuracy_score, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier


BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = BASE_DIR / "dataset"
ASSETS_DIR = BASE_DIR / "assets"

IMAGE_SIZE = (128, 128)
CLASS_NAMES = ["motorcycle", "car"]

X = []
y = []

if not DATASET_DIR.exists():
    raise FileNotFoundError(
        "Dataset folder was not found. Add motorcycle and car image folders under "
        "'image-processing-lab/dataset/' before running this script."
    )

for label, class_name in enumerate(CLASS_NAMES):
    class_folder = DATASET_DIR / class_name

    if not class_folder.exists():
        raise FileNotFoundError(f"Class folder was not found: {class_folder}")

    for file_path in class_folder.iterdir():
        if file_path.suffix.lower() in {".jpg", ".jpeg", ".png"}:
            image = cv2.imread(str(file_path))

            if image is None:
                print("Could not read image:", file_path)
                continue

            gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
            resized_image = cv2.resize(gray_image, IMAGE_SIZE)
            feature_vector = resized_image.flatten()

            X.append(feature_vector)
            y.append(label)

X = np.array(X)
y = np.array(y)

print("Dataset Preparation")
print("Feature matrix X shape:", X.shape)
print("Label vector y shape:", y.shape)
print("Class labels:", CLASS_NAMES)
print("Number of images:", len(X))

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.3,
    random_state=42,
    stratify=y,
)

classifier = KNeighborsClassifier(n_neighbors=1)
classifier.fit(X_train, y_train)

y_pred = classifier.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
cm = confusion_matrix(y_test, y_pred)

print("\nKNN Classification Results")
print("Accuracy:", accuracy)
print("Confusion Matrix:")
print(cm)

disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=CLASS_NAMES)
disp.plot()
plt.title("Confusion Matrix - KNN Classifier")
plt.tight_layout()
plt.savefig(ASSETS_DIR / "knn_confusion_matrix.png", dpi=300)
plt.show()

plt.figure(figsize=(10, 6))

for i in range(min(6, len(X_test))):
    image = X_test[i].reshape(IMAGE_SIZE)

    actual_label = CLASS_NAMES[y_test[i]]
    predicted_label = CLASS_NAMES[y_pred[i]]

    plt.subplot(2, 3, i + 1)
    plt.imshow(image, cmap="gray")
    plt.title(f"Actual: {actual_label}\nPredicted: {predicted_label}")
    plt.axis("off")

plt.tight_layout()
plt.savefig(ASSETS_DIR / "knn_predictions.png", dpi=300)
plt.show()