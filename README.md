# Basic Vision (OpenCV + CVZone)

A small collection of beginner-friendly Python scripts that demonstrate common computer vision tasks using [OpenCV](https://opencv.org/) and [CVZone](https://github.com/cvzone/cvzone).

## What's inside

| Script | What it does |
|---|---|
| `gray_scale.py` | Loads an image and converts it to grayscale. |
| `blur.py` | Applies a Gaussian blur to an image. |
| `crop.py` | Crops a region of an image using pixel coordinates. |
| `text.py` | Draws text on an image. |
| `shapes.py` | Detects edges/contours and highlights shapes in `image.jpeg`. |
| `color_detection.py` | Uses your webcam to detect a color range (HSV) and show the detected contour/center. |

## Requirements

- Python 3.8+
- A webcam (only needed for `color_detection.py`)

Python packages:

```bash
pip install opencv-python cvzone numpy
```

## Setup

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   cd <your-repo-name>
   ```
2. (Optional) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run any script individually, for example:

```bash
python gray_scale.py
python blur.py
python crop.py
python text.py
python shapes.py
python color_detection.py
```

- Press any key to close the image windows (for the image scripts).
- Press `q` to quit the webcam color detection demo.

## Notes

- `shapes.py` reads `image.jpeg` from this folder.
- Some scripts (`gray_scale.py`, `blur.py`, `crop.py`, `text.py`) currently reference an image path like `../Intro_to_image/evaluation_metrics.png`. Update the `cv2.imread(...)` path in those files to point to an image you want to use (for example, `image.jpeg`).
- For `color_detection.py`, you can tune the HSV range by setting `trackBar=True` in `ColorFinder(trackBar=True)` and adjusting the trackbars.

## License

This project is shared for learning purposes. Add a license if you plan to distribute it.
