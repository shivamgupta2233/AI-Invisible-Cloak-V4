from pathlib import Path
import cv2
import time


class Recorder:
    def __init__(self, directory):
        self.directory = Path(directory)
        self.directory.mkdir(parents=True, exist_ok=True)
        self.writer = None
        self.path = None

    @property
    def recording(self):
        return self.writer is not None

    def start(self, width, height, fps):
        if self.recording:
            return
        self.path = self.directory / time.strftime("session_%Y%m%d_%H%M%S.mp4")
        fourcc = cv2.VideoWriter_fourcc(*"mp4v")
        self.writer = cv2.VideoWriter(str(self.path), fourcc, max(10, fps), (width, height))
        if not self.writer.isOpened():
            self.writer.release()
            self.writer = None
            raise RuntimeError("Video recording could not be started.")

    def write(self, frame):
        if self.writer:
            self.writer.write(frame)

    def stop(self):
        if self.writer:
            self.writer.release()
        self.writer = None
