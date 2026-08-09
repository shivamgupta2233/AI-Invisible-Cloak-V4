import cv2
import numpy as np
from config.settings import COLOR_PRESETS, MIN_CONTOUR_AREA


class ColorDetector:
    def __init__(self):
        self.mode = "red"
        self.custom = False
        self.h_low, self.h_high = 0, 10
        self.s_low, self.s_high = 90, 255
        self.v_low, self.v_high = 60, 255
        self.set_preset("red")

    def set_preset(self, name):
        if name not in COLOR_PRESETS:
            return
        self.mode = name
        self.custom = False
        ranges = COLOR_PRESETS[name]
        lo, hi = ranges[0]
        self.h_low, self.s_low, self.v_low = lo
        self.h_high, self.s_high, self.v_high = hi

    def set_custom(self, values):
        self.h_low, self.h_high, self.s_low, self.s_high, self.v_low, self.v_high = values
        self.custom = True
        self.mode = "custom"

    def calibrate_from_roi(self, frame, roi):
        x, y, w, h = roi
        crop = frame[y:y+h, x:x+w]
        if crop.size == 0:
            return False
        hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
        pixels = hsv.reshape(-1, 3)
        # Ignore very dark/gray pixels.
        valid = pixels[(pixels[:, 1] > 50) & (pixels[:, 2] > 50)]
        if len(valid) < 50:
            return False

        low = np.percentile(valid, 5, axis=0)
        high = np.percentile(valid, 95, axis=0)
        h_low = int(max(0, low[0] - 5))
        h_high = int(min(179, high[0] + 5))
        s_low = int(max(0, low[1] - 30))
        s_high = int(min(255, high[1] + 30))
        v_low = int(max(0, low[2] - 30))
        v_high = int(min(255, high[2] + 30))
        self.set_custom((h_low, max(h_low + 1, h_high), s_low,
                         max(s_low + 1, s_high), v_low,
                         max(v_low + 1, v_high)))
        return True

    def create_mask(self, frame):
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = np.zeros(hsv.shape[:2], dtype=np.uint8)

        if self.custom:
            lower = np.array([self.h_low, self.s_low, self.v_low], np.uint8)
            upper = np.array([self.h_high, self.s_high, self.v_high], np.uint8)
            mask = cv2.inRange(hsv, lower, upper)
        else:
            for lo, hi in COLOR_PRESETS[self.mode]:
                mask |= cv2.inRange(
                    hsv,
                    np.array(lo, np.uint8),
                    np.array(hi, np.uint8),
                )

        kernel = np.ones((5, 5), np.uint8)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)
        mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)

        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        cleaned = np.zeros_like(mask)
        for contour in contours:
            if cv2.contourArea(contour) >= MIN_CONTOUR_AREA:
                cv2.drawContours(cleaned, [contour], -1, 255, cv2.FILLED)

        return cv2.GaussianBlur(cleaned, (7, 7), 0)
