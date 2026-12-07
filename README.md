# OpenCV Image Studio

## Project Overview

Our editor helps students turn ordinary photographs into customized, professional-looking images using Python, OpenCV and an interactive graphical user interface (GUI) with a live image preview.

## Platform Compatibility

- **Windows:** Currently supported.
- **macOS:** Planned support, In development and testing.

A platform-specific setup application will automatically check for missing dependencies, install them if necessary, and launch the image editor.

## Editing Features

- Resize images
- Adjust brightness
- Add custom text and captions
- Apply grayscale filters
- Automatic editing preset
- Randomized editing settings

## GUI Features

- Live image preview
- Interactive buttons and sliders
- Editable numerical input fields
- Synchronized brightness slider and numerical value
- Automatic output filenames with `_updated`
- Original file extension preservation
- Error and success notifications
- Original image preservation to prevent cumulative quality loss

## Adjustable Settings

- Image width and height (1–4096 pixels)
- Brightness level (-255 to 255)
- Caption text
- Grayscale (enabled or disabled)

## Automatic Preset

The automatic preset applies three edits:

1. Resize the image to 800 × 600 pixels.
2. Increase brightness by 30.
3. Add the caption "OpenCV Image Studio".

## Randomize

The Randomize button automatically generates different editing settings each time it is clicked:

- Random width and height
- Random brightness level
- Random caption from a predefined selection
- Random grayscale setting

## Reset Features

- **Reset Resolution:** Restores the original image dimensions while preserving other edits.
- **Reset Brightness:** Restores the original brightness while preserving other edits.
- **Reset All Edits:** Restores the original photograph after receiving user confirmation.

## Team Responsibilities

### Mohammed

- Image loading and saving
- Image resizing
- Image preview
- Missing image error handling

### Othman

- Brightness adjustment
- Grayscale filter
- Custom captions
- Image filter functions

### Rashed

- Graphical user interface
- Live preview integration
- Connecting editing functions
- Invalid input handling
- Automatic preset
- Randomize feature
- Reset controls and confirmation
- Automatic installation and platform compatibility

## Libraries Used

| Library | Purpose |
|---|---|
| OpenCV | Image processing |
| NumPy | Pixel and array manipulation |
| Matplotlib | Image visualization |
| Tkinter | Graphical user interface |
| OS | File and path management |
| Random | Randomized editing settings |

## Installation

### Windows — Planned Automatic Setup

1. Open `Setup.exe`.
2. The setup application checks for Python and the required libraries.
3. Missing dependencies are installed automatically.
4. Click **Launch Image Studio**.

### macOS — Planned Automatic Setup

1. Open `Setup.app`.
2. The setup application checks for Python and the required libraries.
3. Missing dependencies are installed automatically.
4. Click **Launch Image Studio**.

An internet connection may be required during initial installation.

### Manual Installation

Install Python 3 before installing the required libraries.

**Windows:**

`python -m pip install opencv-python numpy matplotlib`

**macOS:**

`python3 -m pip install opencv-python numpy matplotlib`

Tkinter, OS and Random are included with standard Python installations from python.org.

## How to Run

### Windows

`python gui.py`

### macOS

`python3 gui.py`

### Using the Editor

1. Click **Open Image** and select a photograph.
2. Adjust the desired editing settings.
3. View the changes in the live preview.
4. Optionally use the Automatic Preset or Randomize feature.
5. Click **Save Image** to export the edited photograph.

## Project Files

| File | Purpose |
|---|---|
| gui.py | Graphical user interface |
| main.py | Editing logic and alternative terminal interface |
| image_utils.py | Image loading, saving, resizing and preview |
| filters.py | Brightness, grayscale and caption functions |
| README.md | Project documentation |

## Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Image loading | Image appears in preview | Passed |
| Image saving | Image saved successfully | Passed |
| Automatic filename | `_updated` added to filename | Passed |
| Image resizing | Dimensions change correctly | Passed |
| Resolution reset | Original dimensions restored | Pending final test |
| Brightness adjustment | Live brightness changes | Passed |
| Brightness numerical input | Slider and value synchronize | Passed |
| Custom caption | Text appears on image | Passed |
| Grayscale toggle | Switch between color and grayscale | Pending final test |
| Automatic preset | Three edits applied | Pending final test |
| Randomize | Random editing settings applied | Pending final test |
| Reset All | Confirmation appears and edits reset | Pending final test |
| Combined edits | Previous edits remain intact | Pending final test |
| Invalid dimensions | Error notification appears | Pending final test |
| Missing image | Error notification appears | Pending final test |
| Windows automatic setup | Missing dependencies installed | Pending |
| macOS compatibility | Application runs successfully | Pending |
| macOS automatic setup | Missing dependencies installed | Pending |
