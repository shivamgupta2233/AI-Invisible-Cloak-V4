# AI-Powered Smart Invisible Cloak
## Final-Year / Major Project Report

### 1. Abstract

This project presents a real-time computer vision system that creates an invisibility effect by replacing a selected cloak-colored region with a previously captured background. The system combines HSV color segmentation, morphological image processing, contour filtering, temporal mask stabilization and alpha compositing. An optional AI segmentation backend can constrain the color mask to a detected person, creating a hybrid AI + traditional computer vision pipeline.

### 2. Problem Statement

Traditional invisibility-cloak demonstrations rely on simple color thresholding and work well only under controlled lighting and backgrounds. Similar-colored objects, shadows, noise and rapid movement can reduce the quality of the effect. The project addresses these limitations through adaptive calibration, mask stabilization and an optional semantic-segmentation backend.

### 3. Objectives

- Build a real-time webcam-based invisibility system.
- Detect multiple cloak colors.
- Provide automatic/custom HSV calibration.
- Reduce segmentation noise.
- Stabilize masks over time.
- Measure FPS, latency and mask coverage.
- Provide screenshot and recording functionality.
- Support optional AI person segmentation.
- Maintain a lightweight non-AI fallback.

### 4. System Architecture

Webcam → preprocessing → HSV segmentation → morphology → contour filtering → temporal stabilization → optional AI person segmentation → hybrid mask → background compositing → dashboard/recording.

### 5. Methodology

#### 5.1 Background Capture
A clean scene is captured and stored as the reference background.

#### 5.2 HSV Segmentation
The live frame is converted from BGR to HSV. Thresholds are applied to isolate the selected cloak color.

#### 5.3 Morphological Processing
Opening reduces small noise and closing fills small gaps.

#### 5.4 Contour Filtering
Regions smaller than the configured minimum contour area are removed.

#### 5.5 Temporal Stabilization
A weighted temporal filter reduces frame-to-frame mask flicker.

#### 5.6 AI Hybrid Mode
When enabled and available, person segmentation is combined with the HSV mask. This constrains cloak replacement to a detected person region.

#### 5.7 Compositing
The stabilized mask is converted to an alpha map and blended with the stored background.

### 6. Performance Metrics

The application reports:

- FPS
- Processing latency in milliseconds
- Mask coverage percentage
- AI confidence when AI mode is active

For an academic report, measurements should be collected on the target machine under multiple lighting conditions rather than invented.

### 7. Experimental Plan

Test at least:

1. Bright indoor lighting
2. Low indoor lighting
3. Outdoor lighting
4. Similar-colored background
5. Moderate movement
6. Fast movement

Record FPS, latency, mask stability and qualitative visual quality.

### 8. Limitations

- The background reference should remain mostly stationary.
- Color segmentation can be affected by lighting.
- Similar-colored objects can be detected.
- AI mode requires additional dependencies and model download.
- Real-time AI performance depends on hardware.

### 9. Future Scope

- Full person/cloth segmentation.
- Depth-camera integration.
- Advanced shadow modeling.
- GPU acceleration.
- Web/mobile deployment.
- Automatic scene-change detection.
- Gesture and voice control.

### 10. Conclusion

The project demonstrates how traditional computer vision can be combined with optional AI segmentation to build a robust real-time invisibility effect. The modular architecture allows the lightweight HSV pipeline to operate independently while providing a path toward AI-assisted segmentation and future research improvements.
