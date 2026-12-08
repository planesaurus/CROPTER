import tkinter as tk
from tkinter import filedialog, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import os
from image_utils import load_image, preview_image
from image_utils import save_image as write_image
from main import apply_edits
import cv2
import random



window = tk.Tk()

window.title("OpenCV Image Studio")
window.geometry(f"{min(1260, window.winfo_screenwidth()-40)}x{min(720, window.winfo_screenheight()-100)}")
window.minsize(640, 400)

# Keep the existing sidebar accessible on smaller screens.
sidebar = tk.Frame(window, bg="#252525", width=280)
sidebar.pack(side="left", fill="y")
sidebar.pack_propagate(False)
controls = tk.Canvas(sidebar, bg="#252525", highlightthickness=0)
scrollbar = tk.Scrollbar(sidebar, orient="vertical", command=controls.yview)
scrollbar.pack(side="right", fill="y")
controls.pack(side="left", fill="both", expand=True)
controls.configure(yscrollcommand=scrollbar.set)
left_panel = tk.Frame(controls, bg="#252525")
panel_item = controls.create_window((0, 0), window=left_panel, anchor="nw")
left_panel.bind("<Configure>", lambda event: controls.configure(scrollregion=controls.bbox("all")))
controls.bind("<Configure>", lambda event: controls.itemconfigure(panel_item, width=event.width))

right_panel = tk.Frame(window, bg="#454545")
right_panel.pack(side="right", fill="both", expand=True)

figure = Figure(figsize=(6, 5), facecolor="#454545")
ax = figure.add_subplot(111)
ax.axis("off")

canvas = FigureCanvasTkAgg(figure, master=right_panel)
canvas.get_tk_widget().pack(fill="both", expand=True)

image = None
original_image = None
original_path = ""
current_caption = ""


def refresh_preview():
    preview_image(image, ax)
    canvas.draw()


def open_image():
    global image, original_path, original_image, current_caption

    file_path = filedialog.askopenfilename(
        filetypes=[("Images", "*.jpg *.jpeg *.png")]
    )

    if file_path:
        loaded_image = load_image(file_path)

        if loaded_image is not None:
            image = loaded_image
            original_image = image.copy()
            original_path = file_path
            current_caption = ""

            caption_entry.delete(0, tk.END)
            grayscale_value.set(False)
            brightness_value.set(0)

            height, width = original_image.shape[:2]

            width_entry.delete(0, tk.END)
            width_entry.insert(0, str(width))

            height_entry.delete(0, tk.END)
            height_entry.insert(0, str(height))

            refresh_preview()

        else:
            messagebox.showerror("Error", "Error loading image.")


open_button = tk.Button(
    left_panel,
    text="Open Image",
    command=open_image
)

open_button.pack(pady=5, padx=10, fill="x")


if image is None:
    ax.text(
        0.5, 0.5,
        "No image loaded",
        fontsize=20,
        ha="center",
        va="center",
        color="white"
    )

    ax.axis("off")
    canvas.draw()


def save_image():
    if image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        return

    filename = os.path.basename(original_path)
    name, extension = os.path.splitext(filename)

    new_filename = name + "_updated" + extension

    filepath = filedialog.asksaveasfilename(
        initialdir=os.path.dirname(original_path),
        initialfile=new_filename,
        defaultextension=extension
    )

    if filepath:
        # Protect the source even if it is selected in the save dialog.
        same_path = os.path.normcase(os.path.realpath(filepath)) == os.path.normcase(os.path.realpath(original_path))
        if os.path.exists(filepath) and os.path.exists(original_path):
            same_path = same_path or os.path.samefile(filepath, original_path)
        if same_path:
            messagebox.showerror("Error", "Choose a different filename to preserve the original image.")
            return
        if write_image(image, filepath):
            messagebox.showinfo("Success", "Image saved successfully!")
        else:
            messagebox.showerror("Error", "Could not save image.")


save_button = tk.Button(
    left_panel,
    text="Save Image",
    command=save_image
)

save_button.pack(pady=5, padx=10, fill="x")


tk.Label(
    left_panel,
    text="Width",
    bg="#252525",
    fg="white"
).pack(pady=5)

width_entry = tk.Entry(left_panel)
width_entry.pack(padx=10, fill="x")


height_label = tk.Label(
    left_panel,
    text="Height",
    bg="#252525",
    fg="white"
)

height_label.pack(pady=5)

height_entry = tk.Entry(left_panel)
height_entry.pack(padx=10, fill="x")


def resize():
    global image

    if image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        return

    try:
        width = int(width_entry.get())
        height = int(height_entry.get())

        if width <= 0 or height <= 0 or width > 4096 or height > 4096:
            messagebox.showerror(
                "Error",
                "Width and height must be between 1 and 4096 pixels!"
            )
            return

        image = apply_edits(
            original_image,
            width,
            height,
            brightness_slider.get(),
            current_caption,
            grayscale_value.get()
        )

        refresh_preview()

    except ValueError:
        messagebox.showerror("Error", "Enter valid dimensions!")


resize_button = tk.Button(
    left_panel,
    text="Resize Image",
    command=resize
)

resize_button.pack(pady=5, padx=10, fill="x")


def reset_resolution():
    global image

    if original_image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        return

    height, width = original_image.shape[:2]

    image = apply_edits(
        original_image,
        width,
        height,
        brightness_slider.get(),
        current_caption,
        grayscale_value.get()
    )

    width_entry.delete(0, tk.END)
    width_entry.insert(0, str(width))

    height_entry.delete(0, tk.END)
    height_entry.insert(0, str(height))

    refresh_preview()


reset_button = tk.Button(
    left_panel,
    text="Reset Resolution",
    command=reset_resolution
)

reset_button.pack(pady=5, padx=10, fill="x")



tk.Label(
    left_panel,
    text="Brightness",
    bg="#252525",
    fg="white"
).pack(pady=5)

brightness_value = tk.IntVar(value=0)
brightness_text = tk.StringVar(value="0")

brightness_frame = tk.Frame(left_panel, bg="#252525")
brightness_frame.pack(padx=10, fill="x")

brightness_slider = tk.Scale(
    brightness_frame,
    from_=-255,
    to=255,
    orient="horizontal",
    variable=brightness_value,
    showvalue=False
)

brightness_slider.pack(side="left", fill="x", expand=True)

brightness_entry = tk.Entry(
    brightness_frame,
    textvariable=brightness_text,
    width=5
)

brightness_entry.pack(side="right", padx=5)


def update_brightness(*args):
    global image

    brightness_text.set(str(brightness_value.get()))

    if image is None:
        return

    try:
        brightness = brightness_value.get()

        if not -255 <= brightness <= 255:
            return

    except tk.TclError:
        return

    height, width = image.shape[:2]

    image = apply_edits(
        original_image,
        width,
        height,
        brightness,
        current_caption,
        grayscale_value.get()
    )

    refresh_preview()


def reset_brightness():
    if image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        return

    brightness_value.set(0)


reset_brightness_button = tk.Button(
    left_panel,
    text="Reset Brightness",
    command=reset_brightness
)

reset_brightness_button.pack(pady=5, padx=10, fill="x")

def brightness_typed(*args):
    # Allow temporary input such as an empty field or "-" while typing.
    try:
        value = int(brightness_text.get())
    except ValueError:
        return
    if -255 <= value <= 255 and value != brightness_value.get():
        brightness_value.set(value)


def validate_brightness(event=None):
    try:
        value = int(brightness_text.get())
        valid = -255 <= value <= 255
    except ValueError:
        valid = False
    if not valid:
        brightness_text.set(str(brightness_value.get()))
        messagebox.showwarning("Brightness", "Enter a whole number from -255 to 255.")
    else:
        brightness_text.set(str(brightness_value.get()))


brightness_value.trace_add("write", update_brightness)
brightness_text.trace_add("write", brightness_typed)
brightness_entry.bind("<Return>", validate_brightness)
brightness_entry.bind("<FocusOut>", validate_brightness)



def update_caption(caption_text):
    global image, current_caption

    if image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        return

    current_caption = caption_text

    height, width = image.shape[:2]

    image = apply_edits(
        original_image,
        width,
        height,
        brightness_slider.get(),
        current_caption,
        grayscale_value.get()
    )

    refresh_preview()


tk.Label(
    left_panel,
    text="Caption Text",
    bg="#252525",
    fg="white"
).pack(pady=5)

caption_entry = tk.Entry(left_panel)
caption_entry.pack(padx=10, fill="x")

caption_button = tk.Button(
    left_panel,
    text="Update Caption",
    command=lambda: update_caption(caption_entry.get())
)

caption_button.pack(pady=5, padx=10, fill="x")



grayscale_value = tk.BooleanVar(value=False)


def update_grayscale():
    global image

    if image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        grayscale_value.set(False)
        return

    height, width = image.shape[:2]

    image = apply_edits(
        original_image,
        width,
        height,
        brightness_slider.get(),
        current_caption,
        grayscale_value.get()
    )

    refresh_preview()


tk.Checkbutton(
    left_panel,
    text="Grayscale",
    variable=grayscale_value,
    command=update_grayscale,
    bg="#252525",
    fg="white",
    selectcolor="#454545"
).pack(pady=5)



def apply_preset():
    global current_caption

    if image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        return

    width_entry.delete(0, tk.END)
    width_entry.insert(0, "800")

    height_entry.delete(0, tk.END)
    height_entry.insert(0, "600")

    caption_entry.delete(0, tk.END)
    caption_entry.insert(0, current_caption)

    grayscale_value.set(False)
    brightness_value.set(30)

    resize()


preset_button = tk.Button(
    left_panel,
    text="Automatic Preset",
    command=apply_preset
)

preset_button.pack(pady=5, padx=10, fill="x")


def reset_all():
    global current_caption

    if original_image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        return

    confirm = messagebox.askyesno(
        "Confirm Reset",
        "Reset all edits and restore the original image?"
    )

    if not confirm:
        return

    current_caption = ""

    caption_entry.delete(0, tk.END)
    grayscale_value.set(False)
    brightness_value.set(0)

    reset_resolution()


reset_all_button = tk.Button(
    left_panel,
    text="Reset All Edits",
    command=reset_all
)

reset_all_button.pack(pady=5, padx=10, fill="x")

def randomize():
    global current_caption

    if image is None:
        messagebox.showwarning("Warning", "No image loaded!")
        return

    random_width = random.randint(300, 1600)
    random_height = random.randint(300, 1600)
    random_brightness = random.randint(-100, 100)

    current_caption = random.choice([
        "Masterpiece",
        "absolute Cinema",
        "What am I looking at?",
        "Trust the process sayin ahh",
        "Random Edition",
        "larp",
        "mogger",
    ])

    width_entry.delete(0, tk.END)
    width_entry.insert(0, str(random_width))

    height_entry.delete(0, tk.END)
    height_entry.insert(0, str(random_height))

    caption_entry.delete(0, tk.END)
    caption_entry.insert(0, current_caption)

    grayscale_value.set(random.choice([True, False]))
    brightness_value.set(random_brightness)

    resize()


random_button = tk.Button(
    left_panel,
    text="Randomize",
    command=randomize
)

random_button.pack(pady=5, padx=10, fill="x")


if __name__ == "__main__":
    window.mainloop()