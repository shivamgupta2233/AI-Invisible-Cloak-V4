"""
Optional AI segmentation backend.

This module does NOT prevent the project from running if ultralytics is absent.
Install the optional AI dependencies with:

    pip install ultralytics

The first AI run may download a YOLO segmentation model.
"""


class OptionalYOLO:
    def __init__(self):
        self.model = None
        self.available = False
        try:
            from ultralytics import YOLO
            self.model = YOLO("yolo11n-seg.pt")
            self.available = True
        except Exception as exc:
            self.error = str(exc)

    def segment_person(self, frame):
        if not self.available:
            return None, 0.0

        try:
            results = self.model.predict(
                source=frame,
                verbose=False,
                conf=0.35,
                imgsz=640,
            )
            result = results[0]
            if result.masks is None or result.boxes is None:
                return None, 0.0

            best_mask = None
            best_conf = 0.0

            for i, cls in enumerate(result.boxes.cls):
                # COCO class 0 = person.
                if int(cls.item()) != 0:
                    continue
                conf = float(result.boxes.conf[i].item())
                mask = result.masks.data[i].cpu().numpy()
                if best_mask is None or conf > best_conf:
                    best_mask = mask
                    best_conf = conf

            if best_mask is None:
                return None, 0.0

            import cv2
            import numpy as np
            mask = cv2.resize(
                best_mask,
                (frame.shape[1], frame.shape[0]),
                interpolation=cv2.INTER_LINEAR,
            )
            return (mask * 255).astype(np.uint8), best_conf
        except Exception:
            return None, 0.0
