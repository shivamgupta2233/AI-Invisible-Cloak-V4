# 🪄 AI-Powered Smart Invisible Cloak

> Real-time hybrid Computer Vision + optional AI segmentation project using Python, OpenCV and NumPy.

## ✨ Highlights

- Real-time webcam invisibility effect
- Red / Green / Blue / Yellow cloak presets
- Custom HSV calibration
- Automatic cloak-color calibration through an ROI
- Morphological noise removal
- Contour filtering
- Temporal mask stabilization
- Soft alpha compositing
- Optional YOLO person segmentation
- Hybrid AI + HSV mode
- FPS / latency / mask coverage analytics
- Screenshot capture
- MP4 video recording
- Side-by-side comparison view
- File logging
- Modular architecture
- macOS AVFoundation support

## 🧠 Architecture

```text
Webcam
  ↓
Frame preprocessing
  ↓
HSV color segmentation ─────┐
  ↓                         │
Morphology                  │
  ↓                         │
Contour filtering           │
  ↓                         │
Temporal stabilization      │
                            ├──→ Hybrid Smart Mask
Optional AI person mask ────┘
              ↓
      Background compositing
              ↓
     Dashboard / Recording
```

## 📁 Structure

```text
AI-Invisible-Cloak-V4/
├── main.py
├── app/
│   ├── core/
│   ├── ai/
│   ├── ui/
│   └── utils/
├── config/
├── models/
├── tests/
├── docs/
├── output/
├── logs/
├── requirements.txt
├── requirements-ai.txt
├── requirements-optional.txt
├── README.md
└── LICENSE
```

## 💻 Installation

### Base mode — recommended first

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python main.py
```

### Optional AI mode

After base mode works:

```bash
pip install -r requirements-ai.txt
python main.py
```

Press `A` to enable/disable AI hybrid mode.

> The first AI activation may download a YOLO segmentation model. AI mode is optional; the base project remains fully functional without it.

## 🍎 macOS camera permission

If OpenCV reports:

```text
not authorized to capture video
```

open:

**System Settings → Privacy & Security → Camera**

Enable access for Terminal or Visual Studio Code, then restart the app.

## 🎮 Controls

| Key | Action |
|---|---|
| `1` | Red |
| `2` | Green |
| `3` | Blue |
| `4` | Yellow |
| `C` | Capture background |
| `R` | Recapture background |
| `A` | AI hybrid mode |
| `M` | Mask preview |
| `T` | Original vs cloak |
| `S` | Screenshot |
| `V` | Start/stop recording |
| `Q` | Quit |

## 🎨 Calibration

The HSV Controls window provides:

- H Low / High
- S Low / High
- V Low / High

Tune these when lighting changes.

## 📊 Output

Screenshots:

```text
output/screenshots/
```

Recordings:

```text
output/recordings/
```

Application logs:

```text
logs/app.log
```

## 🧪 Academic evaluation

Do not claim invented accuracy numbers. Collect measurements on the target laptop using:

- FPS
- latency
- mask coverage
- AI confidence
- qualitative stability

Compare:

1. Basic HSV
2. HSV + morphology
3. HSV + temporal stabilization
4. HSV + AI hybrid

## 🎓 Viva topics

Be prepared to explain:

- BGR vs HSV
- Why HSV is useful for color segmentation
- Morphological opening and closing
- Contours
- Gaussian/temporal smoothing
- Alpha compositing
- Background subtraction/reference background
- Semantic segmentation
- Hybrid AI + CV design
- FPS and latency
- False positives/false negatives
- Lighting sensitivity
- System limitations

## 📝 Suggested final-year title

**AI-Powered Real-Time Invisible Cloak Using Hybrid Computer Vision and Semantic Segmentation**

## ⚠️ Important limitation

This is a visual computer-vision effect, not physical invisibility. It works best with a stationary camera and a visually distinct cloak color.

## License

MIT.
