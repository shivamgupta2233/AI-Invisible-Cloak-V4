import cv2


class Camera:
    def __init__(self, index=0, width=1280, height=720):
        self.index = index
        self.width = width
        self.height = height
        self.cap = None

    def open(self):
        # AVFoundation is preferred on macOS.
        try:
            self.cap = cv2.VideoCapture(self.index, cv2.CAP_AVFOUNDATION)
        except Exception:
            self.cap = cv2.VideoCapture(self.index)

        if not self.cap.isOpened():
            if self.cap:
                self.cap.release()
            self.cap = cv2.VideoCapture(self.index)

        if self.cap.isOpened():
            self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
            self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
            self.cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

        return bool(self.cap and self.cap.isOpened())

    def read(self):
        if not self.cap:
            return None
        ok, frame = self.cap.read()
        return frame if ok else None

    def release(self):
        if self.cap:
            self.cap.release()
            self.cap = None
