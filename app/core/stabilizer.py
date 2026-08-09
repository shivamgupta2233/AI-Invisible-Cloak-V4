import cv2
import numpy as np


class TemporalMaskStabilizer:
    def __init__(self, alpha=0.55):
        self.alpha = alpha
        self.previous = None

    def reset(self):
        self.previous = None

    def apply(self, mask):
        current = mask.astype(np.float32) / 255.0
        if self.previous is None or self.previous.shape != current.shape:
            self.previous = current
        else:
            self.previous = self.alpha * current + (1 - self.alpha) * self.previous
        smoothed = (self.previous * 255).astype(np.uint8)
        return smoothed
