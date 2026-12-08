# OpenCV Image Studio

## Project Overview

OpenCV Image Studio is a Grade 11 IT project that helps students customize photographs using Python and OpenCV. Our graphical user interface provides simple editing controls and a live preview, so users can see their changes before saving an edited copy.

The project has separate **Windows** and **macOS** folders. Both contain the same editing features, with a launcher designed for each operating system.

## Platform Compatibility

| Platform | Status |
|---|---|
| Windows | Application, first-time setup and subsequent launch tested successfully on the Windows test computer. |
| macOS | Launcher prepared for Intel and Apple Silicon Python installations. Syntax validated on Windows; **not yet tested on an actual Mac**. |

Python **3.10 or newer** is required. Keep all project files together, including `setup_environment.py`. The GUI filename is **`GUI.py`**, with uppercase letters.

## Installation and Launch — macOS

1. Copy the **MACOS VERSION** folder to a writable location on the Mac.
2. Open Terminal and change to that folder.
3. Run:

```sh
bash Launch.command
```

To enable double-click launching in Finder, run this once from the project folder:

```sh
chmod +x Launch.command
```

Then double-click **`Launch.command`**. There is no `Setup.app` in this project.

The launcher checks Python locations commonly used by python.org and Homebrew on Intel and Apple Silicon Macs. If Python with Tkinter is missing, it offers to open the official download page. Complete the standard Python installation yourself, then rerun the launcher; Python 3.13 is the version suggested by the launcher. It does not silently install Homebrew or change system settings.

After successful setup, you can also launch directly from this folder:

```sh
.venv/bin/python GUI.py
```

**These instructions and the launcher still require validation on an actual Mac.**

## Editing Features

| Feature | What it does |
|---|---|
| Resize Image | Sets width and height to whole numbers from **1 to 4096 pixels**. |
| Brightness | Adjusts brightness live from **-255 to 255**, using a synchronized slider and numerical field. |
| Update Caption | Adds custom text, replaces the previous caption, or clears it when the field is blank. |
| Grayscale | Toggles between colour and grayscale while preserving other edits. |
| Automatic Preset | Applies the predefined GUI settings described below. |
| Randomize | Selects random dimensions, brightness, caption and grayscale settings. |
| Save Image | Suggests an `_updated` filename and keeps the original file extension. |

The preview updates when edits are applied. Editing always starts from an untouched copy of the original image, avoiding repeated application of filters to already edited pixels. Opening another photograph clears the previous photograph's settings.

The interface includes error and success notifications, editable numerical fields and a scrollable sidebar for smaller windows.

### Automatic Preset

The GUI's **Automatic Preset** button:

1. Resizes the image to **800 × 600 pixels**.
2. Sets brightness to **+30**.
3. Turns grayscale off.
4. Keeps the currently applied caption.

The optional terminal interface uses the caption **OpenCV Image Studio** for its preset.

### Randomize

Each click selects:

- Width and height between **300 and 1600 pixels**.
- Brightness between **-100 and 100**.
- A caption from the project's predefined selection.
- Grayscale enabled or disabled.

### Reset Controls

- **Reset Resolution:** Restores the original dimensions while preserving other edits.
- **Reset Brightness:** Sets brightness back to zero while preserving other edits.
- **Reset All Edits:** Restores the original image after confirmation.

## Using the Editor

1. Click **Open Image** and select a JPG, JPEG or PNG photograph.
2. Enter a width and height, then click **Resize Image** if needed.
3. Adjust brightness with the slider or numerical field. Press Return or leave the field to validate typed input; invalid text returns to the last valid value.
4. Enter caption text and click **Update Caption**. Toggle **Grayscale** or try **Automatic Preset** and **Randomize**.
5. Check the live preview and use the reset controls as needed.
6. Click **Save Image**, choose a destination, and save the edited copy.

For example, `photo.jpg` is suggested as `photo_updated.jpg`. The application blocks saving over the source photograph. Saving over another existing output file is still possible, so check the selected filename.

## Team Responsibilities

| Team Member | Responsibilities |
|---|---|
| **Mohammed** | Image loading and saving, resizing, image previews and missing-image handling. |
| **Othman** | Brightness adjustment, grayscale, custom captions and image filter functions. |
| **Rashed** | Graphical interface, live preview integration, connecting editing functions, invalid-input handling, presets, randomization, reset controls, launchers and platform compatibility. |

## Libraries and Modules

| Library or Module | Purpose |
|---|---|
| OpenCV (`cv2`) | Image processing, resizing, captions and image encoding. |
| NumPy (`numpy`) | Pixel arrays and brightness calculations. |
| Matplotlib (`matplotlib`) | Displaying the image preview. |
| Tkinter (`tkinter`) | Windows, controls and dialogs. |
| `os` and `pathlib` | File and path management. |
| `random` | Random editing settings. |
| `venv`, `subprocess` and `importlib` | Local environment setup, running setup commands and checking imports. |

OpenCV, NumPy and Matplotlib are third-party packages. The other modules are part of Python's standard library, although Tkinter also requires a working Tcl/Tk installation.

## Project Files

| File or Folder | Purpose |
|---|---|
| `GUI.py` | Graphical interface and editing controls. |
| `main.py` | Shared editing logic and optional terminal interface. |
| `image_utils.py` | Image loading, saving, resizing and preview. |
| `filters.py` | Brightness, grayscale and caption functions. |
| `setup_environment.py` | First-run dependency checks and GUI verification. |
| `Launch.bat` / `Launch.command` | Launcher included in the corresponding platform folder. |
| `README.md` | Project instructions and test results. |
| `tests/` | Regression tests, generated test images and recorded results. |

### Optional Terminal Interface

After setup, run `main.py` with the project's virtual-environment Python instead of `GUI.py`. Relative input filenames are searched in an `inputs` folder beside the code; full paths also work. Relative output filenames are saved under `outputs`. Press Return at the output filename prompt to accept the suggested `_updated` name.

## How First-Time Setup Works

The launcher creates a project-local `.venv`, checks Tkinter and the required libraries, and installs missing packages. Pip may also install dependencies required by those packages. Windows can reuse working libraries already installed with Python; macOS uses an isolated environment.

Setup verifies an actual Tk window and Matplotlib Tk canvas before saving the Python location in `python_path.txt`. Later launches use that location directly, without repeating dependency checks. An internet connection is needed when packages must be downloaded.

If the saved Python executable is missing, setup runs again. If the environment is damaged, close the application, remove only this project's `.venv` folder and `python_path.txt`, then rerun the launcher. Read any error in the launcher's console before closing it. Tkinter is supplied with Python and is not installed by the project's pip command.

When transferring the project to another computer, omit `.venv`, `python_path.txt`, `.mplconfig`, `.pip-cache` and `.setup-temp`. These are generated locally; virtual environments and saved Python paths should not be copied between computers.

## Testing

**Last recorded test run: 8 December 2026.** Both project copies passed **13 automated tests each on Windows**: 26 successful test executions, with no failures in the final run. This does **not** establish macOS compatibility.

Test environment: Python 3.10, Tk 8.6.10, OpenCV 5.0.0, NumPy 2.2.6 and Matplotlib 3.10.9.

| Area | Recorded Result |
|---|---|
| Image loading, saving, `_updated` names and original extensions | Passed on Windows. |
| Resize validation and resolution reset | Passed on Windows. |
| Brightness adjustment, numerical synchronization and reset | Passed on Windows. |
| Caption replacement, clearing and grayscale toggle | Passed on Windows. |
| Preset, randomization and both Reset All confirmation responses | Passed on Windows. |
| Combined edits and original image preservation | Passed on Windows. |
| Missing/corrupt images, invalid inputs and consecutive image loading | Passed on Windows. |
| Button layout and sidebar scrolling | Passed on Windows; running interface also inspected visually. |
| Terminal input validation, default names and source-file protection | Passed on Windows. |
| Setup package selection and failure handling | Passed with mocked package-install commands. |
| Windows first-time setup and subsequent launch | Passed using existing Python and libraries. |
| Windows launcher error for missing `GUI.py` | Passed; useful error and nonzero exit code. |
| macOS launcher syntax | Passed using Git Bash on Windows. |
| Fresh Python installation and real missing-package downloads | Not tested. |
| Application and setup on an actual Mac | Not tested. |

Automated tests use generated images and real Tk widgets, with file dialogs and confirmation responses mocked. Native file dialogs were not tested end to end. Original photographs were not overwritten. Detailed output is recorded in `tests/results.txt`.

To rerun the tests after setup, open a terminal in this project folder and run:

```sh
.venv/bin/python -B -m unittest discover -s tests -v
```

The tests create synthetic images inside `tests/`.

## Known Limitations

- Intel and Apple Silicon Macs still need real operating-system testing, including installation, Finder launching, dialogs and screen scaling.
- OpenCV's built-in caption font supports limited characters; basic Latin text works best. Captions cannot remain readable at extremely small image sizes.
- Images are loaded as three-channel colour. Transparency and photographic metadata are not preserved, and JPEG saving uses lossy compression.
- Presets and manual resizing can change the image's proportions because width and height are set independently.
