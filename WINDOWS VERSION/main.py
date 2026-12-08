import os
from image_utils import BASE_DIR
from image_utils import load_image, resize_image, preview_image, save_image
from filters import adjust_brightness, add_text, apply_grayscale

PRESET_WIDTH = 800
PRESET_HEIGHT = 600
PRESET_BRIGHTNESS = 30
PRESET_CAPTION = "OpenCV Image Studio"


def apply_edits(original, width, height, brightness=0, caption="", grayscale=False):

    if original.shape[:2] == (height, width):
        result = original.copy()
    else:
        result = resize_image(original, width, height)

    if brightness != 0:
        result = adjust_brightness(result, brightness)

    if grayscale:
        result = apply_grayscale(result)

    if caption.strip():
        result = add_text(result, caption)

    return result


def automatic_preset(image):
    return apply_edits(
        image,
        PRESET_WIDTH,
        PRESET_HEIGHT,
        PRESET_BRIGHTNESS,
        PRESET_CAPTION
    )


def menu():
    print("\n=== OpenCV Image Studio ===")
    print("1. Resize Image")
    print("2. Adjust Brightness")
    print("3. Add Custom Text")
    print("4. Apply Grayscale")
    print("5. Automatic Preset")
    print("6. Preview Image")
    print("7. Save Image")
    print("8. Exit")


def get_number(message, minimum, maximum):
    while True:
        try:
            value = int(input(message))

            if minimum <= value <= maximum:
                return value

        except ValueError:
            pass

        print(f"Enter a whole number between {minimum} and {maximum}.")


def terminal_main():
    while True:
        filename = input("Enter image filename: ").strip()
        original = load_image(filename)

        if original is not None:
            break

        print("Error: Image not found or unreadable.")

    original_path = os.path.join(BASE_DIR, "inputs", filename)
    height, width = original.shape[:2]

    brightness = 0
    caption = ""
    grayscale = False
    image = original.copy()

    while True:
        menu()
        choice = input("Select an option: ").strip()

        if choice == "1":
            width = get_number("Enter width: ", 1, 4096)
            height = get_number("Enter height: ", 1, 4096)

        elif choice == "2":
            brightness = get_number(
                "Enter brightness (-255 to 255): ",
                -255, 255
            )

        elif choice == "3":
            caption = input("Enter your caption (blank clears it): ")

        elif choice == "4":
            grayscale = not grayscale

        elif choice == "5":
            width = PRESET_WIDTH
            height = PRESET_HEIGHT
            brightness = PRESET_BRIGHTNESS
            caption = PRESET_CAPTION
            grayscale = False

        elif choice == "6":
            preview_image(image)
            continue

        elif choice == "7":
            name, extension = os.path.splitext(os.path.basename(original_path))
            default_name = name + "_updated" + extension
            filename = input(f"Enter output filename [{default_name}]: ").strip() or default_name
            destination = filename if os.path.isabs(filename) else os.path.join(BASE_DIR, "outputs", filename)
            same_path = os.path.normcase(os.path.realpath(destination)) == os.path.normcase(os.path.realpath(original_path))
            if os.path.exists(destination) and os.path.exists(original_path):
                same_path = same_path or os.path.samefile(destination, original_path)
            if same_path:
                print("Choose a different filename to preserve the original image.")
                continue

            if filename and save_image(image, filename):
                print("Image saved successfully!")
            else:
                print("Error saving image.")

            continue

        elif choice == "8":
            print("Thank you for using OpenCV Image Studio!")
            break

        else:
            print("Invalid option. Please try again.")
            continue

        image = apply_edits(
            original, width, height,
            brightness, caption, grayscale
        )

        print("Edit applied successfully!")


if __name__ == "__main__":
    terminal_main()