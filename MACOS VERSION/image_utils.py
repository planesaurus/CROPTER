#mohammeds part
import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


def load_image(filename):
    path = os.path.join(BASE_DIR, "inputs", filename)

    if not os.path.isfile(path):
        return None

    try:
        # NumPy file access also handles Unicode paths on Windows.
        data = np.fromfile(path, dtype=np.uint8)
        return cv2.imdecode(data, cv2.IMREAD_COLOR) if data.size else None
    except (cv2.error, OSError, ValueError):
        return None


def resize_image(image, width, height):
    if not isinstance(width, int) or not isinstance(height, int) or not (1 <= width <= 4096 and 1 <= height <= 4096):
        raise ValueError("Dimensions must be whole numbers between 1 and 4096.")
    if width < image.shape[1] or height < image.shape[0]:
        interpolation = cv2.INTER_AREA
    else:
        interpolation = cv2.INTER_CUBIC

    return cv2.resize(
        image, (width, height),
        interpolation=interpolation
    )


def preview_image(image, ax=None):
    standalone = ax is None

    if standalone:
        _, ax = plt.subplots()

    ax.clear()

    if len(image.shape) == 2:
        ax.imshow(image, cmap="gray", vmin=0, vmax=255)
    else:
        ax.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))

    ax.axis("off")

    if standalone:
        plt.show()


def save_image(image, filename):
    try:
        if not filename or image is None:
            return False
        if not os.path.isabs(filename):
            folder = os.path.join(BASE_DIR, "outputs")
            os.makedirs(folder, exist_ok=True)
            filename = os.path.join(folder, filename)
        extension = os.path.splitext(filename)[1]
        if not extension:
            extension = ".png"
            filename += extension
        success, encoded = cv2.imencode(extension, image)
        if not success:
            return False
        encoded.tofile(filename)
        return True
    except (cv2.error, OSError, ValueError):
        return False
