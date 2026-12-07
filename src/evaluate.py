
from pathlib import Path
from collections import defaultdict

import torch
from torchvision import datasets
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

from predict import load_model, image_transform

PROJECT_DIR = Path(__file__).resolve().parent.parent
TEST_DIR = PROJECT_DIR / "test_images"

def evaluate_model():
    if not TEST_DIR.exists():
        print("ERROR: test_images folder not found!")
        return

    model, class_names = load_model()
    dataset = datasets.ImageFolder(
        TEST_DIR,
        is_valid_file=lambda path: Path(path).suffix.lower()
                                   in [".jpg", ".jpeg", ".png", ".jfif", ".webp", ".bmp"]
    )

    if len(dataset) == 0:
        print("ERROR: No test images found!")
        return

    if dataset.classes != class_names:
        print("ERROR: Test folder categories do not match model categories.")
        print("Expected:", class_names)
        print("Found:", dataset.classes)
        return

    actual = []
    predicted = []

    print("\nEvaluating EcoVision AI...\n")

    for image_path, label in dataset.samples:
        from PIL import Image

        image = Image.open(image_path).convert("RGB")
        tensor = image_transform(image).unsqueeze(0)

        with torch.no_grad():
            output = model(tensor)
            prediction = output.argmax(dim=1).item()

        actual.append(label)
        predicted.append(prediction)

        print(
            f"{Path(image_path).name}: "
            f"Actual = {class_names[label]}, "
            f"Predicted = {class_names[prediction]}"
        )

    print("\n" + "=" * 45)
    print("       ECOVISION AI EVALUATION")
    print("=" * 45)

    accuracy = accuracy_score(actual, predicted)
    print(f"\nAccuracy: {accuracy * 100:.2f}%")

    print("\nClassification Report:")
    print(classification_report(
        actual,
        predicted,
        labels=list(range(len(class_names))),
        target_names=class_names,
        zero_division=0
    ))

    print("Confusion Matrix:")
    print(confusion_matrix(
        actual,
        predicted,
        labels=list(range(len(class_names)))
    ))

if __name__ == "__main__":
    evaluate_model()
