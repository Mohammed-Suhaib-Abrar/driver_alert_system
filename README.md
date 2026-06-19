# Driver Alert System - Quick Start

## Requirements
- Python **3.9 or 3.10** (not 3.11+)  
  Download: https://python.org/downloads
- A working **webcam**
- **VS Code** (optional, for editing)

---

## Run in 2 Steps

### Windows
1. Double-click **`run.bat`**  
   *(It auto-creates a virtual environment and installs everything)*

### Mac / Linux
1. Open terminal in this folder
2. Run:
   ```bash
   chmod +x run.sh && ./run.sh
   ```

---

## Run Manually in VS Code

Open the folder in VS Code, then in the terminal:

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run
python Drowsiness_detection.py
```

**Select interpreter in VS Code:**  
`Ctrl+Shift+P` → `Python: Select Interpreter` → pick `./venv/Scripts/python.exe`

---

## Controls
| Key | Action |
|-----|--------|
| `Q` | Quit the detector window |

---

## Troubleshooting

| Problem | Fix |
|---------|-----|
| Webcam not opening | Edit `Drowsiness_detection.py`, change `VideoCapture(0)` → `VideoCapture(1)` |
| TensorFlow install fails | Make sure you're using Python 3.9 or 3.10 |
| No sound | Make sure `data/drowsiness_alert.mp3` exists |
| Alarm not triggering | Eyes must be closed for 10 consecutive frames |

---

## File Structure
```
driver_alert_system/
├── data/
│   ├── haarcascade_frontalface_default.xml
│   ├── haarcascade_lefteye_2splits.xml
│   ├── haarcascade_righteye_2splits.xml
│   └── drowsiness_alert.mp3
├── drowiness_detector.h5       ← trained CNN model
├── Drowsiness_detection.py     ← main script
├── requirements.txt
├── run.bat                     ← Windows one-click launcher
└── run.sh                      ← Mac/Linux launcher
```
