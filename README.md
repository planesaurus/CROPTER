# OpenCV Image Studio

## Project Overview

OpenCV Image Studio is a Grade 11 IT project that helps students customize photographs using Python and OpenCV.

The application provides a graphical user interface with a live preview, allowing users to resize images, adjust brightness, add captions and apply grayscale before saving an edited copy.

Separate folders contain the Windows and macOS versions.

## Platform Compatibility

| Platform | Status |
|---|---|
| Windows | Application, first-time setup and subsequent launch tested successfully on the Windows test computer. |
| macOS | Launcher prepared for Intel and Apple Silicon Python installations. Syntax checked on Windows; **not yet tested on an actual Mac**. |

**Requirements:** Python 3.10 or newer, Tkinter, OpenCV, NumPy and Matplotlib.

An internet connection is required during setup if packages need to be downloaded.

## Features

- Live image preview.
- Image resizing with dimension validation.
- Brightness adjustment using a synchronized slider and numerical field.
- Custom captions with replacement and clearing.
- Grayscale toggle.
- Automatic editing preset.
- Randomized editing settings.
- Individual resolution and brightness resets.
- Reset All Edits with confirmation.
- Automatic `_updated` output filenames.
- Preservation of the original file extension.
- Protection against saving over the source photograph.
- Error and success notifications.
- Scrollable controls for smaller windows.

Each edit is rebuilt from an untouched copy of the original image, preserving other applied settings without repeatedly applying filters to edited pixels.

## Installation and Launch

### Windows

1. Open the **WINDOWS VERSION** folder.
2. Double-click **`Launch.bat`**.
3. Allow first-time setup to check Python and prepare the project environment.
4. The editor opens automatically when setup succeeds.

If suitable Python is missing, the launcher asks before installing Python 3.13 for the current user through winget. If installation is unavailable or fails, install Python with Tcl/Tk enabled and run the launcher again.

After successful setup, use `Launch.bat` for future sessions.

### macOS

1. Copy **MACOS VERSION** to a writable location on your Mac.
2. Open Terminal in that folder.
3. Run:

```sh
bash Launch.command
```

To enable double-click launching in Finder, run this once:

```sh
chmod +x Launch.command
```

Then double-click **`Launch.command`**.

The launcher checks Python locations commonly used by python.org and Homebrew on Intel and Apple Silicon Macs. If suitable Python with Tkinter is missing, it offers to open the official download page. Complete the Python installation, then run the launcher again.

**The macOS application and setup process still require testing on an actual Mac.**

### First-Time Setup

The launchers:

- Create a local `.venv` environment.
- Check Tkinter and the required libraries.
- Request installation of missing packages.
- Verify a working Tk window and Matplotlib Tk canvas.
- Save the Python location in `python_path.txt` after successful verification.

Later launches use the saved Python location without repeating dependency checks.

Windows can reuse working libraries already installed with Python. macOS uses an isolated environment. Pip may install additional dependencies required by missing packages.

## Using the Editor

1. Click **Open Image** and select a JPG, JPEG or PNG photograph.
2. Enter the desired dimensions and click **Resize Image**.
3. Adjust brightness using the slider or numerical field.
4. Enter text and click **Update Caption**.
5. Toggle **Grayscale**, or try **Automatic Preset** and **Randomize**.
6. Review the preview and use the reset controls if needed.
7. Click **Save Image** and choose an output location.

Saving `photo.jpg` suggests the filename `photo_updated.jpg`.

The application blocks saving over the source photograph. Other existing output files can still be replaced, so check the destination filename.

Opening another photograph clears the previous photograph’s editing settings.

## Adjustable Settings

| Setting | Accepted Values |
|---|---|
| Width | Whole numbers from 1 to 4096 pixels |
| Height | Whole numbers from 1 to 4096 pixels |
| Brightness | Whole numbers from -255 to 255 |
| Caption | Custom text; blank text clears the applied caption |
| Grayscale | Enabled or disabled |

Brightness changes appear live. Press Return or leave the numerical field to validate typed input. Invalid text is replaced with the last valid value.

### Automatic Preset

The GUI preset:

1. Resizes the image to **800 × 600 pixels**.
2. Sets brightness to **+30**.
3. Turns grayscale off.
4. Preserves the currently applied caption.

The optional terminal interface uses **OpenCV Image Studio** as its preset caption.

### Randomize

The Randomize button selects:

- Width and height between **300 and 1600 pixels**.
- Brightness between **-100 and 100**.
- A caption from a predefined selection.
- Grayscale enabled or disabled.

### Reset Controls

| Control | Behaviour |
|---|---|
| Reset Resolution | Restores the original dimensions while preserving other edits. |
| Reset Brightness | Sets brightness to zero while preserving other edits. |
| Reset All Edits | Restores the original image after confirmation. |

## Team Responsibilities

| Team Member | Responsibilities |
|---|---|
| **Mohammed** | Image loading, saving, resizing, previews and missing-image handling. |
| **Othman** | Brightness adjustment, grayscale, custom captions and image filter functions. |
| **Rashed** | GUI, live preview integration, connecting editing functions, invalid-input handling, presets, randomization, reset controls, launchers and platform compatibility. |

## Libraries Used

| Library or Module | Purpose |
|---|---|
| OpenCV (`cv2`) | Image processing, resizing, captions and image encoding |
| NumPy | Pixel arrays and brightness calculations |
| Matplotlib | Image previews |
| Tkinter | Graphical interface and dialogs |
| `os` and `pathlib` | File and path management |
| `random` | Randomized editing settings |
| `venv`, `subprocess` and `importlib` | Environment setup and dependency checks |

OpenCV, NumPy and Matplotlib are third-party packages. The other modules belong to Python’s standard library, although Tkinter also needs a working Tcl/Tk installation.

## Project Files

Each platform folder contains:

| File | Purpose |
|---|---|
| `GUI.py` | Graphical interface and editing controls |
| `main.py` | Shared editing logic and optional terminal interface |
| `image_utils.py` | Image loading, saving, resizing and preview |
| `filters.py` | Brightness, grayscale and caption functions |
| `setup_environment.py` | First-run setup and GUI verification |
| `README.md` | Instructions and testing information |
| `tests/` | Automated tests, generated images and recorded results |

The Windows folder also contains **`Launch.bat`**. The macOS folder contains **`Launch.command`**.

Keep the filename **`GUI.py`** capitalized correctly, especially on case-sensitive filesystems.

## Testing

**Recorded test date: 8 December 2026**

Both project copies passed **13 automated tests each on Windows**, giving **26 successful test executions** with no failures in the final run.

| Test Area | Result |
|---|---|
| Loading, saving, automatic filenames and file extensions | Passed on Windows |
| Resizing, dimension validation and resolution reset | Passed on Windows |
| Brightness adjustment, synchronization and reset | Passed on Windows |
| Caption replacement, clearing and grayscale toggle | Passed on Windows |
| Preset, randomization and reset confirmation responses | Passed on Windows |
| Combined edits and original image preservation | Passed on Windows |
| Invalid inputs, missing images and consecutive image loading | Passed on Windows |
| Button layout and sidebar scrolling | Passed on Windows |
| Terminal input validation and source protection | Passed on Windows |
| Setup package selection and failure handling | Passed with package installation mocked |
| Windows first-time setup and subsequent launch | Passed using existing Python and libraries |
| macOS launcher syntax | Passed using Git Bash on Windows |
| Fresh Python installation and actual missing-package downloads | Not tested |
| Application and setup on an actual Mac | Not tested |

Tests use generated images and real Tk widgets. File dialogs and confirmation responses are mocked; native file-dialog interaction was not tested end to end.

The running Windows interface was also inspected visually. Original photographs were not overwritten.

Detailed results are stored in `tests/results.txt` within each platform folder.

### Running the Tests

After setup, run the appropriate command from the platform folder.

**Windows:**

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
```

**macOS:**

```sh
.venv/bin/python -B -m unittest discover -s tests -v
```

The macOS command is provided for future testing; it has not been executed on a Mac.

## Troubleshooting

- **Missing project file:** Keep the Python files and launcher together.
- **Tkinter error:** Ensure the Python installation includes working Tcl/Tk support.
- **Package download failure:** Check internet access and read the launcher’s console error.
- **Damaged environment:** Close the application, remove this project’s `.venv` folder and `python_path.txt`, then rerun the launcher.

When uploading or moving the project, omit these machine-specific generated items:

- `.venv/`
- `python_path.txt`
- `.mplconfig/`
- `.pip-cache/`
- `.setup-temp/`
- `__pycache__/`

The launcher recreates its local environment on the destination computer.

## Known Limitations

- Real macOS testing is still required on Intel and Apple Silicon hardware.
- OpenCV’s built-in caption font has limited character support; basic Latin text works best.
- Captions may be unreadable on very small images.
- Transparency and photographic metadata are not preserved.
- JPEG saving uses lossy compression.
- Setting width and height independently can change an image’s proportions.
