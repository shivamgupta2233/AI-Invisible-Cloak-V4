from pathlib import Path
import time
import cv2

from app.core.camera import Camera
from app.core.background import BackgroundManager
from app.core.color_detector import ColorDetector
from app.core.stabilizer import TemporalMaskStabilizer
from app.core.compositor import Compositor
from app.ai.optional_yolo import OptionalYOLO
from app.ui.dashboard import Dashboard
from app.utils.recorder import Recorder
from app.utils.logger import setup_logger


BASE_DIR = Path(__file__).resolve().parents[2]


class InvisibleCloakPipeline:
    def __init__(self):
        self.camera = Camera()
        self.background = BackgroundManager()
        self.detector = ColorDetector()
        self.stabilizer = TemporalMaskStabilizer()
        self.compositor = Compositor()
        self.dashboard = Dashboard()
        self.recorder = Recorder(BASE_DIR / "output" / "recordings")
        self.logger = setup_logger(BASE_DIR)
        self.ai = None

        self.screenshot_dir = BASE_DIR / "output" / "screenshots"
        self.screenshot_dir.mkdir(parents=True, exist_ok=True)

        self.fps = 0.0
        self.last_time = time.perf_counter()

    def _ensure_ai(self):
        if self.ai is None:
            self.logger.info("Initializing optional AI segmentation backend.")
            self.ai = OptionalYOLO()
            if not self.ai.available:
                self.logger.warning("AI backend unavailable: %s", getattr(self.ai, "error", "unknown"))

    def _combine_masks(self, color_mask, ai_mask):
        if ai_mask is None:
            return color_mask

        # Hybrid mask: cloak-color region constrained to detected person.
        # This reduces false positives from similarly colored background objects.
        return cv2.bitwise_and(color_mask, ai_mask)

    def run(self):
        if not self.camera.open():
            raise RuntimeError(
                "Camera could not be opened. On macOS allow Camera access for "
                "Terminal/VS Code: System Settings > Privacy & Security > Camera."
            )

        print("\n=== AI-Powered Smart Invisible Cloak V4 ===")
        print("C/R: background | 1-4: colors | A: AI | M: mask | S: screenshot")
        print("V: recording | T: side-by-side | Q: quit")
        print("Keep the camera stationary for the best result.\n")

        try:
            while True:
                start = time.perf_counter()
                frame = self.camera.read()
                if frame is None:
                    break

                frame = cv2.flip(frame, 1)

                if not self.background.ready:
                    self.background.capture(frame)

                # Trackbar changes become a custom HSV profile.
                self.dashboard._read()
                if self.dashboard.changed:
                    self.detector.set_custom((
                        self.dashboard.h_low, self.dashboard.h_high,
                        self.dashboard.s_low, self.dashboard.s_high,
                        self.dashboard.v_low, self.dashboard.v_high,
                    ))
                    self.dashboard.changed = False

                color_mask = self.detector.create_mask(frame)
                ai_mask = None
                confidence = 0.0
                mode = self.detector.mode.upper()

                if self.dashboard.ai_enabled:
                    self._ensure_ai()
                    if self.ai.available:
                        ai_mask, confidence = self.ai.segment_person(frame)
                        if ai_mask is not None:
                            mode = "AI+HSV"

                mask = self._combine_masks(color_mask, ai_mask)
                mask = self.stabilizer.apply(mask)

                bg = self.background.get(frame.shape)
                result = self.compositor.apply(frame, bg, mask)

                elapsed = time.perf_counter() - start
                fps_now = 1.0 / elapsed if elapsed > 0 else 0
                self.fps = fps_now if self.fps == 0 else 0.9 * self.fps + 0.1 * fps_now

                coverage = cv2.countNonZero(mask) / mask.size * 100
                status = "ACTIVE" if coverage > 0.8 else "IDLE"
                latency = elapsed * 1000

                self.dashboard.recording = self.recorder.recording
                self.dashboard.draw_hud(
                    result, self.fps, mode, status, confidence, coverage, latency
                )

                if self.recorder.recording:
                    self.recorder.write(result)

                if self.dashboard.show_mask:
                    cv2.imshow("Segmentation Mask", mask)

                if self.dashboard.show_side_by_side:
                    comparison = self.compositor.side_by_side(frame, result)
                    cv2.imshow("Original | Cloak", comparison)

                cv2.imshow("AI Invisible Cloak", result)

                key = cv2.waitKey(1) & 0xFF
                if key == ord("q"):
                    break
                elif key in (ord("c"), ord("r")):
                    self.background.capture(frame)
                    self.stabilizer.reset()
                    self.logger.info("Background recaptured.")
                elif key == ord("1"):
                    self.detector.set_preset("red")
                    self.dashboard.sync(self.detector)
                elif key == ord("2"):
                    self.detector.set_preset("green")
                    self.dashboard.sync(self.detector)
                elif key == ord("3"):
                    self.detector.set_preset("blue")
                    self.dashboard.sync(self.detector)
                elif key == ord("4"):
                    self.detector.set_preset("yellow")
                    self.dashboard.sync(self.detector)
                elif key == ord("m"):
                    self.dashboard.show_mask = not self.dashboard.show_mask
                    if not self.dashboard.show_mask:
                        cv2.destroyWindow("Segmentation Mask")
                elif key == ord("t"):
                    self.dashboard.show_side_by_side = not self.dashboard.show_side_by_side
                    if not self.dashboard.show_side_by_side:
                        cv2.destroyWindow("Original | Cloak")
                elif key == ord("a"):
                    self.dashboard.ai_enabled = not self.dashboard.ai_enabled
                    if self.dashboard.ai_enabled:
                        self._ensure_ai()
                        if not self.ai.available:
                            print("AI backend unavailable. Install optional AI dependencies with:")
                            print("pip install -r requirements-ai.txt")
                            self.dashboard.ai_enabled = False
                elif key == ord("s"):
                    filename = self.screenshot_dir / time.strftime("cloak_%Y%m%d_%H%M%S.jpg")
                    cv2.imwrite(str(filename), result)
                    self.logger.info("Screenshot saved: %s", filename)
                    print(f"Screenshot saved: {filename}")
                elif key == ord("v"):
                    if self.recorder.recording:
                        self.recorder.stop()
                        print("Recording stopped.")
                    else:
                        h, w = result.shape[:2]
                        self.recorder.start(w, h, max(10, int(self.fps)))
                        print(f"Recording started: {self.recorder.path}")

        finally:
            self.recorder.stop()
            self.camera.release()
            self.dashboard.close()
            cv2.destroyAllWindows()
