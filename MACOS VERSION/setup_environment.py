"""First-run checks only; editing code remains in the original four modules."""
import importlib
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
os.environ["MPLCONFIGDIR"] = str(ROOT / ".mplconfig")
os.environ["PIP_CACHE_DIR"] = str(ROOT / ".pip-cache")
os.environ["TMPDIR"] = str(ROOT / ".setup-temp")
os.environ["TEMP"] = os.environ["TMPDIR"]
os.environ["TMP"] = os.environ["TMPDIR"]
Path(os.environ["TMPDIR"]).mkdir(exist_ok=True)
PACKAGES = {"cv2": "opencv-python", "numpy": "numpy", "matplotlib": "matplotlib"}


def verify():
    import tkinter as tk
    import cv2
    import numpy as np
    from matplotlib.figure import Figure
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
    root = tk.Tk()
    root.withdraw()
    try:
        figure = Figure()
        figure.add_subplot().imshow(cv2.cvtColor(np.zeros((2, 2, 3), dtype=np.uint8), cv2.COLOR_BGR2RGB))
        FigureCanvasTkAgg(figure, master=root).draw()
        root.update_idletasks()
    finally:
        root.destroy()


def setup():
    if sys.version_info < (3, 10):
        raise RuntimeError("Python 3.10 or newer is required.")
    # Tk is supplied by Python, not by pip.
    import tkinter as tk
    root = tk.Tk()
    root.withdraw()
    root.update_idletasks()
    root.destroy()
    missing = []
    for module, package in PACKAGES.items():
        try:
            importlib.import_module(module)
        except ModuleNotFoundError as error:
            if error.name != module:
                raise RuntimeError(f"{module} is installed but broken: {error}") from error
            missing.append(package)
    if missing:
        print("Installing missing libraries:", ", ".join(missing), flush=True)
        subprocess.run([sys.executable, "-m", "ensurepip"], check=True)
        subprocess.run([sys.executable, "-m", "pip", "install", *missing], check=True)
    verify()
    # Write the completion marker only after the real GUI checks succeed.
    temporary = ROOT / "python_path.tmp"
    temporary.write_text(sys.executable + "\n", encoding="utf-8")
    temporary.replace(ROOT / "python_path.txt")
    print("First-time setup completed.")


if __name__ == "__main__":
    try:
        if "--inside-venv" not in sys.argv:
            import venv
            environment = ROOT / ".venv"
            # Windows can reuse working installed libraries without modifying them.
            venv.EnvBuilder(with_pip=True, system_site_packages=(sys.platform == "win32")).create(environment)
            executable = environment / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
            subprocess.run([str(executable), "-B", str(Path(__file__).resolve()), "--inside-venv"], check=True)
        else:
            setup()
    except Exception as error:
        print(f"Setup failed: {error}", file=sys.stderr)
        print("Check internet access and folder permissions. Tkinter must be included with Python.", file=sys.stderr)
        print("For a damaged environment, remove .venv and python_path.txt from this project, then retry.", file=sys.stderr)
        sys.exit(1)
