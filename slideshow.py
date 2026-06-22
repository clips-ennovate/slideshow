#!/usr/bin/env python3
import argparse
import os
import random
import time
import tkinter as tk
import glob
from PIL import Image, ImageTk, ImageSequence

# --- Arguments ---
parser = argparse.ArgumentParser(description="Python Slideshow Viewer")
parser.add_argument("--size", default="1700x1440", help="Window size WIDTHxHEIGHT")
parser.add_argument("--folders", nargs="+", required=True,
                    help="Folders or patterns (supports * and **)")
parser.add_argument("--duration", type=float, default=4,
                    help="Duration for static images")
parser.add_argument("--randomize", type=lambda x: x.lower() == 'true',
                    default=True, help="Randomize order")
parser.add_argument("--fullscreen", action="store_true",
                    help="Run fullscreen, ignoring --size")
args = parser.parse_args()

width, height = map(int, args.size.lower().split("x"))

# --- Collect images ---
image_extensions = (".png", ".jpg", ".jpeg", ".webp")

image_paths = []
folders_to_walk = []

for pattern in args.folders:
    matches = glob.glob(pattern, recursive=True)

    if not matches:
        print(f"Warning: No matches for {pattern}")

    for match in matches:
        if os.path.isfile(match):
            if match.lower().endswith(image_extensions):
                image_paths.append(os.path.abspath(match))

        elif os.path.isdir(match):
            folders_to_walk.append(os.path.abspath(match))

# --- Walk folders ---
for folder in folders_to_walk:
    for root_dir, _, files in os.walk(folder):
        for file in files:
            if file.lower().endswith(image_extensions):
                image_paths.append(os.path.join(root_dir, file))

image_paths = list(image_paths)

if not image_paths:
    print("No images found in the specified folders.")
    exit(1)

if args.randomize:
    random.shuffle(image_paths)

# --- Tkinter setup ---
root = tk.Tk()
root.configure(bg="black")

if args.fullscreen:
    root.attributes("-fullscreen", True)
    root.update_idletasks()
    width, height = root.winfo_screenwidth(), root.winfo_screenheight()
    # Allow exiting fullscreen with Escape / q
    root.bind("<Escape>", lambda e: root.destroy())
    root.bind("q", lambda e: root.destroy())
else:
    root.overrideredirect(True)
    root.geometry(f"{width}x{height}+0+0")

canvas = tk.Canvas(root, width=width, height=height,
                   highlightthickness=0, bg="black")
canvas.pack(fill="both", expand=True)

tk_imgs = []
current_index = [0]

# --- Image helpers ---
def scale_to_window(img, window_w, window_h):
    if img.width == 0 or img.height == 0:
        return None, 0, 0

    img_ratio = img.width / img.height
    window_ratio = window_w / window_h

    if img_ratio >= 1:
        scale = window_w / img.width
        if img.height * scale > window_h:
            scale = window_h / img.height
    else:
        scale = window_h / img.height
        if img.width * scale > window_w:
            scale = window_w / img.width

    new_w = max(1, int(img.width * scale))
    new_h = max(1, int(img.height * scale))
    img_resized = img.resize((new_w, new_h), Image.LANCZOS)

    x = (window_w - new_w) // 2
    y = (window_h - new_h) // 2

    return img_resized, x, y

def display_static(img_path):
    try:
        img = Image.open(img_path)
        img.load()
    except Exception as e:
        print(f"Warning: Cannot open {img_path}: {e}")
        return None

    img, x, y = scale_to_window(img, width, height)
    if img is None:
        return None

    tk_img = ImageTk.PhotoImage(img)
    tk_imgs.clear()
    tk_imgs.append(tk_img)

    canvas.delete("all")
    canvas.create_image(x, y, image=tk_img, anchor="nw")
    root.update()
    time.sleep(args.duration)
    return tk_img

def display_animated_webp(img_path):
    try:
        img = Image.open(img_path)
        img.load()
    except Exception as e:
        print(f"Warning: Cannot open {img_path}: {e}")
        return None

    if not getattr(img, "is_animated", False):
        return display_static(img_path)

    frames = []
    durations = []
    x = y = 0

    for frame in ImageSequence.Iterator(img):
        frame_copy = frame.convert("RGBA")
        frame_copy, x, y = scale_to_window(frame_copy, width, height)
        if frame_copy:
            frames.append(ImageTk.PhotoImage(frame_copy))
            durations.append(frame.info.get("duration", 100) / 1000)

    tk_imgs.clear()
    tk_imgs.extend(frames)

    for idx, frame in enumerate(frames):
        if current_index[0] != image_paths.index(img_path):
            break
        canvas.delete("all")
        canvas.create_image(x, y, image=frame, anchor="nw")
        root.update()
        time.sleep(durations[idx])

    return frames[-1] if frames else None

# --- Main loop ---
while True:
    img_path = image_paths[current_index[0]]
    ext = os.path.splitext(img_path)[1].lower()

    if ext == ".webp":
        display_animated_webp(img_path)
    else:
        display_static(img_path)

    current_index[0] = (current_index[0] + 1) % len(image_paths)

root.mainloop()
