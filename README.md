# OpenCV Image Studio

## Project Overview

Our editor helps students turn ordinary photographs into customized, professional-looking images using Python, OpenCV and an interactive graphical user interface (GUI) with a live image preview.

## Platform Compatibility

- **Windows:** Currently supported.
- **macOS:** Planned support, currently under development.

A platform-specific setup application will automatically check for missing dependencies, install them if necessary, and launch the image editor. Existing dependencies will not be reinstalled.

## Editing Features

- Resize images
- Adjust brightness
- Add custom text
- Apply grayscale filters
- Reset original image resolution

## GUI Features

- Live image preview
- Interactive buttons and sliders
- Editable numerical settings
- File selection window
- Automatic output filenames with `_updated`
- Original file extension preservation
- Error and success notifications

## Adjustable Settings

- Image dimensions (1–4096 pixels)
- Brightness level (-255 to 255)
- Caption text

## Automatic Preset

1. Resize the image.
2. Adjust brightness.
3. Add a custom caption.

## Team Responsibilities

### Mohammed

- Image loading and saving
- Image resizing
- Image preview
- Missing image error handling

### Othman

- Brightness adjustment
- Grayscale filter
- Custom text
- Adjustable settings

### Rashed

- Graphical user interface
- Live preview integration
- Automatic preset
- Connecting editing functions
- Invalid input handling
- Automatic installation and platform compatibility

## Installation

### Windows — Planned Automatic Setup

1. Open `Setup.exe`.
2. The setup application will check whether Python and the required libraries are installed.
3. Any missing dependencies will be installed automatically.
4. Click **Launch Image Studio**.

### macOS — Planned Automatic Setup

1. Open `Setup.app`.
2. Allow the setup application to check for missing dependencies.
3. Any missing dependencies will be installed automatically.
4. Click **Launch Image Studio**.

An internet connection may be required during the initial installation.

### Manual Installation — Windows and macOS

Install Python 3 from the official Python website.

**Windows:**

`python -m pip install opencv-python numpy matplotlib`

**macOS:**

`python3 -m pip install opencv-python numpy matplotlib`

Tkinter and OS are included with standard Python installations from python.org.

## How to Run

### Automatic Launcher (Planned)

Open the setup application for your operating system and click **Launch Image Studio**.

### Manual Launch

On Windows, run:

`python gui.py`

On macOS, run:

`python3 gui.py`

### Using the Editor

1. Click **Open Image** and select a photograph.
2. Select an editing feature.
3. Adjust the desired settings.
4. View the changes in the live preview.
5. Click **Save Image** to export the edited photograph.

## Testing

| Test | Expected Result | Actual Result |
|---|---|---|
| Portrait preset | Three edits applied | Pending |
| Landscape image | All four edits work | Pending |
| Adjustable settings | Different outputs | Pending |
| Missing image | Error notification | Pending |
| Invalid dimensions | Error notification | Pending |
| Image loading | Image appears in preview | Passed |
| Image saving | Image saved successfully | Passed |
| Automatic filename | `_updated` added to filename | Passed |
| Resolution reset | Original resolution restored | Pending |
| Windows automatic setup | Missing dependencies installed | Pending |
| macOS compatibility | Application runs successfully | Pending |
| macOS automatic setup | Missing dependencies installed | Pending |
