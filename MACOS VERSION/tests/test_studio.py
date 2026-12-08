"""Run with python -B tests/test_studio.py; uses generated images only."""
import hashlib
import importlib.util
import os
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
os.environ["MPLCONFIGDIR"] = str(ROOT / ".mplconfig")
import cv2
import numpy as np
import tkinter as tk
from image_utils import load_image, save_image, resize_image
from main import apply_edits
spec = importlib.util.spec_from_file_location("studio_gui", ROOT / "GUI.py")
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)
DATA = ROOT / "tests" / "generated"
DATA.mkdir(exist_ok=True)
rng = np.random.default_rng(11)
source = rng.integers(0, 256, (90, 120, 3), dtype=np.uint8)
paths = [DATA / "photo.PNG", DATA / "second.jpeg", DATA / "unicode_صورة.png"]
for path in paths:
    assert save_image(source, str(path))
hashes = {p: hashlib.sha256(p.read_bytes()).digest() for p in paths}
errors = []
g.window.report_callback_exception = lambda *args: errors.append(args)


class StudioTests(unittest.TestCase):
    def setUp(self):
        self.dialogs = []
        for name in ["showerror", "showwarning", "showinfo"]:
            mock = patch.object(g.messagebox, name).start()
            self.dialogs.append(mock)
        with patch.object(g.filedialog, "askopenfilename", return_value=str(paths[0])):
            g.open_image()
        g.window.update()

    def tearDown(self):
        patch.stopall()
        self.assertFalse(errors)
        for p in paths:
            self.assertEqual(hashlib.sha256(p.read_bytes()).digest(), hashes[p])

    def dimensions(self, w, h):
        for entry, value in [(g.width_entry,w),(g.height_entry,h)]:
            entry.delete(0, tk.END)
            entry.insert(0, str(value))

    def test_loading_and_missing_images(self):
        for p in paths:
            self.assertEqual(load_image(str(p)).shape, source.shape)
        self.assertIsNone(load_image(str(DATA / "missing.png")))
        empty = DATA / "empty.png"; empty.write_bytes(b"")
        self.assertIsNone(load_image(str(empty)))
        bad = DATA / "invalid.png"; bad.write_text("not an image")
        self.assertIsNone(load_image(str(bad)))

    def test_save_names_extensions_and_source_protection(self):
        for p in paths:
            with patch.object(g.filedialog, "askopenfilename", return_value=str(p)):
                g.open_image()
            target = p.with_name(p.stem + "_updated" + p.suffix)
            with patch.object(g.filedialog, "asksaveasfilename", return_value=str(target)) as dialog:
                g.save_image()
                self.assertEqual(dialog.call_args.kwargs["initialfile"], target.name)
            self.assertEqual(load_image(str(target)).shape, source.shape)
            with patch.object(g.filedialog, "asksaveasfilename", return_value=str(p)):
                g.save_image()
            self.assertTrue(self.dialogs[0].called)
        self.assertFalse(save_image(source, str(DATA / "bad.unsupported")))
        self.assertFalse(save_image(source, str(DATA / "absent" / "file.png")))

    def test_resize_validation_and_resolution_reset(self):
        for w,h in [(0,20),(-1,10),(4097,1),(20,"abc"),("1.5",20),("",20)]:
            self.dimensions(w,h); g.resize()
            np.testing.assert_array_equal(g.image, source)
        self.dimensions(60,40); g.resize()
        self.assertEqual(g.image.shape, (40,60,3))
        g.reset_resolution()
        np.testing.assert_array_equal(g.image, source)
        self.assertEqual(resize_image(source,1,1).shape,(1,1,3))
        self.assertEqual(resize_image(source,4096,1).shape,(1,4096,3))
        with self.assertRaises(ValueError): resize_image(source,0,1)

    def test_brightness_sync_invalid_and_reset(self):
        for value in [-255,-20,0,20,255]:
            g.brightness_slider.set(value); g.window.update()
            self.assertEqual(g.brightness_text.get(), str(value))
            expected = np.clip(source.astype(np.int16)+value,0,255).astype(np.uint8)
            np.testing.assert_array_equal(g.image,expected)
        for value in ["-", "", "abc", "999", "1.5"]:
            previous=g.image.copy(); g.brightness_text.set(value); g.window.update()
            np.testing.assert_array_equal(g.image,previous)
            g.validate_brightness()
            self.assertEqual(g.brightness_text.get(),str(g.brightness_slider.get()))
        g.brightness_text.set("-45"); g.window.update()
        self.assertEqual(g.brightness_slider.get(),-45)
        g.reset_brightness(); np.testing.assert_array_equal(g.image,source)

    def test_caption_replacement_clear_and_preserved_edits(self):
        self.dimensions(160,100); g.resize()
        g.brightness_text.set("30")
        g.update_caption("First")
        g.update_caption("Replacement")
        g.grayscale_value.set(True); g.update_grayscale()
        np.testing.assert_array_equal(g.image, apply_edits(source,160,100,30,"Replacement",True))
        g.reset_resolution()
        np.testing.assert_array_equal(g.image, apply_edits(source,120,90,30,"Replacement",True))
        g.reset_brightness()
        np.testing.assert_array_equal(g.image, apply_edits(source,120,90,0,"Replacement",True))
        g.grayscale_value.set(False); g.update_grayscale()
        g.update_caption("")
        np.testing.assert_array_equal(g.image,source)
        np.testing.assert_array_equal(g.original_image,source)

    def test_preset_randomize_and_reset_confirmation(self):
        g.update_caption("Keep caption"); g.apply_preset()
        np.testing.assert_array_equal(g.image,apply_edits(source,800,600,30,"Keep caption",False))
        g.random.seed(11); g.randomize()
        h,w=g.image.shape[:2]
        self.assertTrue(300 <= w <= 1600 and 300 <= h <= 1600)
        self.assertTrue(-100 <= g.brightness_value.get() <= 100)
        np.testing.assert_array_equal(g.image,apply_edits(source,w,h,g.brightness_value.get(),g.current_caption,g.grayscale_value.get()))
        previous=g.image.copy()
        with patch.object(g.messagebox,"askyesno",return_value=False): g.reset_all()
        np.testing.assert_array_equal(g.image,previous)
        with patch.object(g.messagebox,"askyesno",return_value=True): g.reset_all()
        np.testing.assert_array_equal(g.image,source)
        self.assertEqual(g.caption_entry.get(),"")
        self.assertEqual(g.brightness_value.get(),0)
        self.assertFalse(g.grayscale_value.get())

    def test_open_consecutively_cancel_and_missing(self):
        g.randomize()
        with patch.object(g.filedialog,"askopenfilename",return_value=str(paths[1])): g.open_image()
        np.testing.assert_array_equal(g.image,load_image(str(paths[1])))
        self.assertEqual(g.current_caption,"")
        self.assertEqual(g.brightness_value.get(),0)
        previous=g.image.copy()
        for filename in ["",str(DATA / "missing.png")]:
            with patch.object(g.filedialog,"askopenfilename",return_value=filename): g.open_image()
            np.testing.assert_array_equal(g.image,previous)

    def test_no_image_actions(self):
        g.image=g.original_image=None
        for action in [g.save_image,g.resize,g.reset_resolution,g.reset_brightness,g.update_grayscale,g.apply_preset,g.randomize,g.reset_all]: action()
        g.update_caption("test")
        self.assertGreaterEqual(self.dialogs[1].call_count,9)

    def test_layout_and_scroll(self):
        g.window.geometry("1000x700"); g.window.update()
        for button in [g.open_button,g.save_button,g.resize_button,g.reset_button,g.reset_brightness_button,g.caption_button,g.preset_button,g.reset_all_button,g.random_button]:
            self.assertTrue(button.winfo_ismapped())
            self.assertGreaterEqual(button.winfo_height(),button.winfo_reqheight())
        g.window.geometry("640x400"); g.window.update()
        g.controls.yview_moveto(1); g.window.update()
        bottom=g.random_button.winfo_rooty()+g.random_button.winfo_height()
        self.assertLessEqual(bottom,g.controls.winfo_rooty()+g.controls.winfo_height())
        g.controls.yview_moveto(0)


if __name__ == "__main__":
    try:
        unittest.main(verbosity=2)
    finally:
        g.window.destroy()
