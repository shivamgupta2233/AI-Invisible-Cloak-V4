import cv2
import numpy as np


class Compositor:
    def apply(self, frame, background, mask, strength=1.0):
        if background is None:
            return frame.copy()

        alpha = (mask.astype(np.float32) / 255.0) * strength
        alpha = alpha[..., None]

        result = (
            frame.astype(np.float32) * (1.0 - alpha)
            + background.astype(np.float32) * alpha
        )
        return np.clip(result, 0, 255).astype(np.uint8)

    def side_by_side(self, original, result):
        h = min(original.shape[0], result.shape[0])
        w = min(original.shape[1], result.shape[1])
        left = cv2.resize(original, (w // 2, h // 2))
        right = cv2.resize(result, (w // 2, h // 2))
        return np.hstack([left, right])
