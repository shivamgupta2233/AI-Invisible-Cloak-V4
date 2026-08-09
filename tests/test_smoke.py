import numpy as np
from app.core.color_detector import ColorDetector
from app.core.stabilizer import TemporalMaskStabilizer
from app.core.compositor import Compositor


def test_detector_mask_shape():
    frame = np.zeros((240, 320, 3), dtype=np.uint8)
    detector = ColorDetector()
    mask = detector.create_mask(frame)
    assert mask.shape == frame.shape[:2]


def test_stabilizer_shape():
    mask = np.zeros((100, 120), dtype=np.uint8)
    out = TemporalMaskStabilizer().apply(mask)
    assert out.shape == mask.shape


def test_compositor_shape():
    frame = np.zeros((100, 120, 3), dtype=np.uint8)
    bg = np.ones_like(frame) * 100
    mask = np.ones((100, 120), dtype=np.uint8) * 255
    result = Compositor().apply(frame, bg, mask)
    assert result.shape == frame.shape
    assert result.mean() > 0
