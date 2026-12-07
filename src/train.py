
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn

from torch.utils.data import (
    DataLoader,
    Subset,
    WeightedRandomSampler
)

from torchvision import datasets, transforms, models
from torchvision.models import MobileNet_V2_Weights

from sklearn.model_selection import train_test_split


# ----------------------------------
# 1. PROJECT CONFIGURATION
# ----------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATASET_DIR = PROJECT_DIR / "dataset"
MODEL_DIR = PROJECT_DIR / "model"

MODEL_DIR.mkdir(exist_ok=True)

BATCH_SIZE = 16
EPOCHS = 8
IMAGE_SIZE = 224

DEVICE = torch.device("cpu")

print("=" * 50)
print("       ECOVISION AI - IMPROVED TRAINING")
print("=" * 50)

print("Device:", DEVICE)


# ----------------------------------
# 2. FIND DATASET
# ----------------------------------

categories = [
    "cardboard", "glass", "metal",
    "paper", "plastic", "trash"
]

dataset_root = None

possible_folders = [
    DATASET_DIR,
    *[p for p in DATASET_DIR.rglob("*") if p.is_dir()]
]

for folder in possible_folders:
    if all((folder / category).is_dir() for category in categories):
        dataset_root = folder
        break

if dataset_root is None:
    raise FileNotFoundError(
        "Could not find all six category folders!"
    )

print("Dataset found:", dataset_root)


# ----------------------------------
# 3. DATA AUGMENTATION
# ----------------------------------

mean = [0.485, 0.456, 0.406]
std = [0.229, 0.224, 0.225]

train_transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.RandomHorizontalFlip(p=0.5),
    transforms.RandomRotation(degrees=10),
    transforms.ToTensor(),
    transforms.Normalize(mean, std)
])

validation_transform = transforms.Compose([
    transforms.Resize((IMAGE_SIZE, IMAGE_SIZE)),
    transforms.ToTensor(),
    transforms.Normalize(mean, std)
])


# ----------------------------------
# 4. LOAD AND SPLIT DATASET
# ----------------------------------

base_dataset = datasets.ImageFolder(dataset_root)

class_names = base_dataset.classes
labels = np.array(base_dataset.targets)

train_indices, val_indices = train_test_split(
    np.arange(len(labels)),
    test_size=0.20,
    random_state=42,
    stratify=labels
)

train_dataset = Subset(
    datasets.ImageFolder(
        dataset_root,
        transform=train_transform
    ),
    train_indices
)

validation_dataset = Subset(
    datasets.ImageFolder(
        dataset_root,
        transform=validation_transform
    ),
    val_indices
)

print("\nCategories:", class_names)
print("Training images:", len(train_dataset))
print("Validation images:", len(validation_dataset))


# ----------------------------------
# 5. CLASS BALANCING
# ----------------------------------

train_labels = labels[train_indices]

class_counts = np.bincount(
    train_labels,
    minlength=len(class_names)
)

print("\nOriginal training distribution:")

for name, count in zip(class_names, class_counts):
    print(f"{name}: {count}")

class_weights = 1.0 / class_counts

sample_weights = class_weights[train_labels]

sampler = WeightedRandomSampler(
    weights=torch.DoubleTensor(sample_weights),
    num_samples=len(sample_weights),
    replacement=True
)

train_loader = DataLoader(
    train_dataset,
    batch_size=BATCH_SIZE,
    sampler=sampler,
    num_workers=0
)

validation_loader = DataLoader(
    validation_dataset,
    batch_size=BATCH_SIZE,
    shuffle=False,
    num_workers=0
)


# ----------------------------------
# 6. LOAD MOBILENETV2
# ----------------------------------

print("\nLoading pretrained MobileNetV2...")

weights = MobileNet_V2_Weights.DEFAULT

model = models.mobilenet_v2(weights=weights)

for parameter in model.features.parameters():
    parameter.requires_grad = False

input_features = model.classifier[1].in_features

model.classifier[1] = nn.Linear(
    input_features,
    len(class_names)
)

model = model.to(DEVICE)


# ----------------------------------
# 7. LOSS AND OPTIMIZER
# ----------------------------------

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.classifier.parameters(),
    lr=0.001
)


# ----------------------------------
# 8. TRAINING
# ----------------------------------

print("\nStarting improved training...\n")

best_val_accuracy = -1.0

model_path = MODEL_DIR / "ecovision_mobilenetv2.pth"

for epoch in range(EPOCHS):

    model.train()
    model.features.eval()

    running_loss = 0.0
    correct = 0
    total = 0

    for images, labels_batch in train_loader:

        images = images.to(DEVICE)
        labels_batch = labels_batch.to(DEVICE)

        optimizer.zero_grad()

        outputs = model(images)
        loss = criterion(outputs, labels_batch)

        loss.backward()
        optimizer.step()

        running_loss += loss.item()

        predicted = outputs.argmax(dim=1)

        total += labels_batch.size(0)
        correct += (
            predicted == labels_batch
        ).sum().item()

    training_accuracy = 100 * correct / total
    average_loss = running_loss / len(train_loader)

    # Validation
    model.eval()

    val_correct = 0
    val_total = 0

    with torch.no_grad():

        for images, labels_batch in validation_loader:

            images = images.to(DEVICE)
            labels_batch = labels_batch.to(DEVICE)

            outputs = model(images)
            predicted = outputs.argmax(dim=1)

            val_total += labels_batch.size(0)

            val_correct += (
                predicted == labels_batch
            ).sum().item()

    validation_accuracy = 100 * val_correct / val_total

    print(f"\nEpoch {epoch + 1}/{EPOCHS}")
    print(f"Training accuracy: {training_accuracy:.2f}%")
    print(f"Validation accuracy: {validation_accuracy:.2f}%")
    print(f"Average loss: {average_loss:.4f}")

    # Save best model
    if validation_accuracy > best_val_accuracy:

        best_val_accuracy = validation_accuracy

        torch.save(
            {
                "model_state_dict": model.state_dict(),
                "class_names": class_names
            },
            model_path
        )

        print("New best model saved!")

    print("-" * 45)


# ----------------------------------
# 9. TRAINING COMPLETED
# ----------------------------------

print("\n" + "=" * 50)
print("       IMPROVED TRAINING COMPLETED")
print("=" * 50)

print(f"Best validation accuracy: {best_val_accuracy:.2f}%")
print("Model saved at:", model_path)

print("=" * 50)
