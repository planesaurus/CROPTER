#othamns part


import cv2
import numpy as np


def adjust_brightness(image, brightness_delta):
    brightness_delta = max(-255, min(255, int(brightness_delta)))

    adjusted = image.astype("int16") + brightness_delta

    return np.clip(adjusted, 0, 255).astype("uint8")


def add_text(image, caption_text):
    text = caption_text.strip()

    if not text:
        raise ValueError("Caption text cannot be empty.")

    output = image.copy()
    height, width = output.shape[:2]

    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = max(0.5, width / 900.0)
    pad = max(1, min(10, height // 10, width // 10))
    thickness = max(1, int(round(font_scale * 2)))

    (text_w, text_h), baseline = cv2.getTextSize(
        text, font, font_scale, thickness
    )

    if text_w > max(1, width - 2 * pad) or text_h + baseline > max(1, height - 2 * pad):
        font_scale *= min(
            max(1, width - 2 * pad) / max(1, text_w),
            max(1, height - 2 * pad) / max(1, text_h + baseline)
        )
        font_scale = max(0.01, font_scale)
        thickness = max(1, int(round(font_scale * 2)))

        (text_w, text_h), baseline = cv2.getTextSize(
            text, font, font_scale, thickness
        )

    bar_height = text_h + baseline + pad * 2
    bar_top = max(0, height - bar_height)

    overlay = output.copy()

    cv2.rectangle(
        overlay,
        (0, bar_top),
        (width - 1, height - 1),
        (20, 20, 20),
        -1
    )

    cv2.addWeighted(overlay, 0.7, output, 0.3, 0, output)

    text_x = max(0, (width - text_w) // 2)
    text_y = max(0, min(height - 1, bar_top + pad + text_h))

    cv2.putText(
        output,
        text,
        (text_x, text_y),
        font,
        font_scale,
        (255, 255, 255),
        thickness,
        cv2.LINE_AA
    )

    return output


def apply_grayscale(image):
    if len(image.shape) == 2:
        return cv2.cvtColor(image, cv2.COLOR_GRAY2BGR)

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)