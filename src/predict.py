
from pathlib import Path

import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image


# Find project directory
PROJECT_DIR = Path(__file__).resolve().parent.parent

# Model location
MODEL_PATH = PROJECT_DIR / "model" / "ecovision_mobilenetv2.pth"

DEVICE = torch.device("cpu")


# Image preprocessing
image_transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(
        mean=[0.485, 0.456, 0.406],
        std=[0.229, 0.224, 0.225]
    )
])


# Load trained model
def load_model():

    if not MODEL_PATH.exists():
        raise FileNotFoundError("Trained model not found!")

    checkpoint = torch.load(
        MODEL_PATH,
        map_location=DEVICE,
        weights_only=True
    )

    class_names = checkpoint["class_names"]

    model = models.mobilenet_v2(weights=None)

    input_features = model.classifier[1].in_features

    model.classifier[1] = nn.Linear(
        input_features,
        len(class_names)
    )

    model.load_state_dict(checkpoint["model_state_dict"])

    model.to(DEVICE)
    model.eval()

    return model, class_names


# Predict waste category
def predict_image(image):

    model, class_names = load_model()

    image = image.convert("RGB")

    image_tensor = image_transform(image)
    image_tensor = image_tensor.unsqueeze(0)

    with torch.no_grad():

        outputs = model(image_tensor)

        probabilities = torch.softmax(outputs, dim=1)[0]

        confidence, predicted_index = torch.max(
            probabilities, dim=0
        )

    category = class_names[predicted_index.item()]

    return {
        "category": category,
        "confidence": confidence.item() * 100,
        "probabilities": {
            name: probability.item() * 100
            for name, probability in zip(
                class_names, probabilities
            )
        }
    }
