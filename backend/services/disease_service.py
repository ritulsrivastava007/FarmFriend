from pathlib import Path


def analyze_crop_image(image_path: str) -> dict:
    """
    Analyze a crop image and return disease information.

    The actual ML model will be integrated here later.
    """

    path = Path(image_path)

    if not path.exists():
        raise FileNotFoundError("Crop image not found.")

    return {
        "disease": "Analysis Pending",
        "confidence": 0.0,
        "severity": "Unknown",
        "symptoms": [],
        "treatment": [],
        "prevention": []
    }