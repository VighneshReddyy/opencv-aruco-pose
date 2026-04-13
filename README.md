# OpenCV ArUco & Pose Estimation

Collection of scripts for detecting ArUco markers, estimating pose, and computing distances using OpenCV.

## Features
- ArUco marker detection (4x4, 5x5 dictionaries)
- Pose estimation using camera calibration
- Distance estimation from camera
- Multiple implementation variants for experimentation

## Files
- `aruco.py` – Basic detection
- `aruco_5x5.py` – 5x5 dictionary support
- `aruco_distance.py` – Distance estimation
- `aruco_original.py` – Reference implementation

## Requirements
- Python 3.x
- OpenCV (`cv2`)
- NumPy

## Applications
- Robotics navigation
- AR overlays
- Marker-based tracking
