
from PIL import Image, ImageStat, ImageFilter
import numpy as np


def analyze_condition(image):
    """
    Basic local image-condition analysis.
    This uses visual image features, not a trained condition-recognition model.
    """

    image = image.convert("RGB")
    image = image.resize((224, 224))

    pixels = np.array(image)

    brightness = np.mean(pixels)
    contrast = np.std(pixels)

    # Estimate image detail using edge intensity
    gray = image.convert("L")
    edges = gray.filter(ImageFilter.FIND_EDGES)
    edge_strength = np.mean(np.array(edges))

    observations = []

    if brightness < 65:
        observations.append("The image appears relatively dark.")

    if contrast < 35:
        observations.append("The image has relatively low visual contrast.")

    if edge_strength < 8:
        observations.append("Few strong edges or details are visible.")

    if not observations:
        observations.append("The image contains visible details.")

    return {
        "brightness": round(float(brightness), 2),
        "contrast": round(float(contrast), 2),
        "edge_strength": round(float(edge_strength), 2),
        "observations": observations,
        "limitation": (
            "These are basic visual measurements. "
            "They cannot reliably identify wetness, contamination, "
            "recyclability or material damage."
        )
    }
