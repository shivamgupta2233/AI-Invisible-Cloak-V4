import cv2
import numpy as np


class Dashboard:
    def __init__(self):
        self.window = "AI Invisible Cloak - Controls"
        self.show_mask = False
        self.show_side_by_side = False
        self.ai_enabled = False
        self.recording = False
        self.calibration = False
        self.changed = False

        self.h_low, self.h_high = 0, 10
        self.s_low, self.s_high = 90, 255
        self.v_low, self.v_high = 60, 255

        cv2.namedWindow(self.window, cv2.WINDOW_NORMAL)
        cv2.resizeWindow(self.window, 440, 360)

        self._building = True
        self._bar("H Low", 0, 179)
        self._bar("H High", 10, 179)
        self._bar("S Low", 90, 255)
        self._bar("S High", 255, 255)
        self._bar("V Low", 60, 255)
        self._bar("V High", 255, 255)
        self._building = False
        self._read()

    def _bar(self, name, value, max_value):
        cv2.createTrackbar(name, self.window, value, max_value, self._callback)

    def _read(self):
        self.h_low = cv2.getTrackbarPos("H Low", self.window)
        self.h_high = cv2.getTrackbarPos("H High", self.window)
        self.s_low = cv2.getTrackbarPos("S Low", self.window)
        self.s_high = cv2.getTrackbarPos("S High", self.window)
        self.v_low = cv2.getTrackbarPos("V Low", self.window)
        self.v_high = cv2.getTrackbarPos("V High", self.window)

    def _callback(self, _):
        if not self._building:
            self._read()
            self.changed = True

    def sync(self, detector):
        values = [
            ("H Low", detector.h_low), ("H High", detector.h_high),
            ("S Low", detector.s_low), ("S High", detector.s_high),
            ("V Low", detector.v_low), ("V High", detector.v_high),
        ]
        for name, value in values:
            max_value = 179 if name.startswith("H") else 255
            cv2.setTrackbarPos(name, self.window, max(0, min(max_value, int(value))))
        self._read()
        self.changed = False

    def draw_hud(self, frame, fps, mode, status, confidence, coverage, latency):
        overlay = frame.copy()
        cv2.rectangle(overlay, (10, 10), (650, 145), (15, 15, 15), -1)
        cv2.addWeighted(overlay, 0.78, frame, 0.22, 0, frame)

        lines = [
            f"MODE: {mode} | CLOAK: {status}",
            f"FPS: {fps:.1f} | Latency: {latency:.1f} ms",
            f"AI confidence: {confidence:.1%} | Mask: {coverage:.1f}%",
            "1-4 Color | C/R Background | M Mask | A AI | S Shot | V Video | Q Quit",
        ]
        y = 38
        for i, text in enumerate(lines):
            scale = 0.62 if i < 3 else 0.45
            cv2.putText(
                frame, text, (22, y), cv2.FONT_HERSHEY_SIMPLEX,
                scale, (255, 255, 255), 2 if i < 3 else 1, cv2.LINE_AA
            )
            y += 28

        if self.recording:
            cv2.circle(frame, (frame.shape[1] - 32, 32), 10, (0, 0, 255), -1)
            cv2.putText(frame, "REC", (frame.shape[1] - 80, 38),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 2)

    def close(self):
        try:
            cv2.destroyWindow(self.window)
        except cv2.error:
            pass
