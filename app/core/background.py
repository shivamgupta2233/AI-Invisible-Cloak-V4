import cv2
import numpy as np


class BackgroundManager:
    def __init__(self):
        self.image = None

    @property
    def ready(self):
        return self.image is not None

    def capture(self, frame):
        self.image = frame.copy()

    def get(self, shape):
        if self.image is None:
            return None
        if self.image.shape != shape:
            return cv2.resize(self.image, (shape[1], shape[0]))
        return self.image
