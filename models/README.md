# Models

The base project works without a downloaded AI model.

For optional AI mode:

```bash
pip install -r requirements-ai.txt
```

On first AI activation, the Ultralytics backend may download `yolo11n-seg.pt`.

The model is intentionally not bundled in the ZIP because model files are large and may have separate licensing/distribution considerations.
