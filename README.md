# STER-I-NAV: Sterile Gesture-Controlled Navigation System

## Overview

**STER-I-NAV** (Sterile Interactive Navigation) is a touchless, gesture-controlled computer interface designed for sterile clinical environments, particularly for use during dental and surgical procedures. By using a standard webcam and hand-gesture recognition, clinicians can interact with imaging software (e.g., CBCT/3D dental scans) without breaking sterility.

The system uses **MediaPipe** for real-time hand landmark detection and translates predefined hand gestures into mouse and keyboard actions, eliminating the need for touch-based peripherals in sterile fields.

---

## Features

| Gesture | Action |
|---|---|
| Index Finger Up | Cursor Move |
| Index + Middle Fingers (pinch) | Left Click |
| Index + Thumb Pinch (hold) | Left-Click Drag (Move Slice) |
| Middle + Thumb Pinch (hold) | Right-Click Drag (Rotate 3D) |
| Index + Middle + Ring Fingers Up | Scroll Mode |
| Two Hands (spread / contract) | Zoom In / Zoom Out |
| Pinky Finger Only Up | Voice Typing Mode |
| Closed Fist (hold 1.5 s) | Toggle System Lock / Unlock |

- **Real-time performance dashboard** (FPS, latency) via a local Flask web interface
- **Voice command** listener for hands-free text entry (`Win + H` hotkey)
- **System Lock mode** to pause all gesture recognition safely
- **Desktop shortcut** auto-created on first launch (packaged `.exe` only)
- **Splash screen** on startup when running as a compiled executable

---

## Repository Structure

```
Sterinavinstall_article/
├── app.py                  # Main application (Flask server + gesture engine — packaged build)
├── sterile.py              # Standalone gesture script (development / script mode)
├── HandTrackingModule.py   # Custom MediaPipe hand-tracking module
├── check_lib.py            # Dependency checker script
├── make_icon.py            # Utility to generate a rounded ICO icon from PNG
├── Sterinavinstall.spec    # PyInstaller build specification
├── icon.ico                # Application icon
├── static/
│   ├── css/style.css       # Dashboard stylesheet
│   ├── js/main.js          # Dashboard JavaScript
│   └── img/logo.png        # Application logo
├── templates/
│   ├── home.html           # Landing/home page template
│   └── index.html          # Gesture dashboard template
├── README.md               # This file
└── LICENSE.txt             # MIT Licence
```

> **Note:** The `build/` and `dist/` directories are PyInstaller artefacts and are excluded from this repository via `.gitignore`.

---

## Requirements

### Python Version
- Python 3.9 (recommended)

### Python Dependencies

Install all dependencies using pip:

```bash
pip install opencv-python mediapipe autopy pyautogui numpy flask speechrecognition psutil pywebview winshell pywin32 pillow pyinstaller
```

| Package | Purpose |
|---|---|
| `opencv-python` | Camera capture and image processing |
| `mediapipe` | Hand landmark detection |
| `autopy` | Low-level mouse movement |
| `pyautogui` | Mouse clicks, keyboard shortcuts |
| `numpy` | Numerical operations |
| `flask` | Local web server for the dashboard |
| `speechrecognition` | Voice command input |
| `psutil` | System process utilities |
| `pywebview` | Embedded browser window |
| `winshell` | Desktop shortcut creation |
| `pywin32` | Windows COM interface |
| `pillow` | Image processing (icon generation) |
| `pyinstaller` | Packaging to standalone `.exe` |

---

## Installation and Usage

### Option 1: Run from Source

1. Clone this repository:
   ```bash
   git clone https://github.com/harivela242/Sterinavinstall_article.git
   cd Sterinavinstall_article
   ```

2. Install dependencies:
   ```bash
   pip install opencv-python mediapipe autopy pyautogui numpy flask speechrecognition psutil pywebview winshell pywin32 pillow
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. The dashboard will open automatically in a webview window. Navigate to `http://127.0.0.1:5000` in your browser if the window does not appear.

### Option 2: Standalone Executable

A pre-built Windows executable (`Ster-I-Nav.exe`) may be distributed separately. Run it directly — no Python installation is required.

### Option 3: Build from Source

To compile the executable yourself using PyInstaller:

```bash
pip install pyinstaller
pyinstaller Sterinavinstall.spec
```

The compiled executable will appear in the `dist/` folder.

---

## How It Works

1. **Camera Capture** — OpenCV reads frames from the default webcam at 640 × 480 px.
2. **Hand Detection** — MediaPipe detects up to 2 hands and returns 21 landmarks per hand.
3. **Gesture Classification** — `HandTrackingModule.py` classifies which fingers are raised and measures pinch distances to identify the active gesture.
4. **Action Dispatch** — Based on the detected gesture, `autopy` or `pyautogui` moves the mouse, triggers clicks, drags, scrolls, or fires keyboard shortcuts.
5. **Web Dashboard** — A local Flask server streams the annotated camera feed and publishes mode/FPS/latency metrics consumed by the browser UI.

---

## Clinical Application

STER-I-NAV was developed to support navigation of CBCT and 3D dental imaging software during clinical procedures without requiring a scrub assistant or breaking sterile technique. The gesture set maps directly to common imaging-software interactions:

- **Move Slice** → scrolling through axial/coronal/sagittal CBCT slices
- **Rotate 3D** → rotating a 3D volumetric model
- **Zoom** → zooming in/out of radiographic images
- **Cursor + Click** → selecting landmarks and measurement tools

---

## Authors

Developed at **KSR Institute / Table Clinic Project**.

---

## Licence

This project is licensed under the **MIT Licence** — see the [LICENSE.txt](LICENSE.txt) file for details.
