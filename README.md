# Object Measurement Tool

## 📏 Overview
A Python tool using OpenCV to measure real-world object sizes from images by calibrating with a reference object of known size.

## ✨ Features
- Interactive point selection with mouse clicks
- Real-time pixel distance calculation  
- Automatic scale factor computation
- Two-step measurement workflow (calibration → measurement)

## 🔧 Requirements
```bash
pip install opencv-python
```

## 🚀 Quick Start
```python
import cv2
from measurement_tool import get_points
```

# Load image
```python
img = cv2.imread("image.jpg")

# Calibrate with reference object
ref_points = get_points(img, 2, "Select reference object endpoints")
ref_pixels = distance between points
scale = real_size(cm) / ref_pixels

# Measure target object  
target_points = get_points(img, 2, "Select target object")
target_size = pixel_distance × scale
```

## 📋 How It Works
1. **Calibration**: User selects two points on reference object (known size)
2. **Scale Calculation**: Converts pixels to cm
3. **Measurement**: User selects target object points → real size computed

## ⚠️ Limitations
- Objects should be in same plane (perspective distortion)
- Clear edges needed for accuracy
- Reference object must be visible

## 🎯 Planned Features

### High Priority
- Multiple measurement types (rectangle, circle)
- Export results to CSV
- Undo/redo for point selection

### Medium Priority  
- GUI improvement (PyQt/Tkinter)
- Perspective correction
- Edge detection assistance

### Future Ideas
- Batch processing
- Angle measurement
- Area calculation
- Lens distortion correction

## 📊 Use Cases
- Manufacturing quality control
- Biological specimen measurement
- Engineering documentation
- Forensics and inspection

## 🤝 Contributing
Feature requests and pull requests welcome! Check our planned features list.
