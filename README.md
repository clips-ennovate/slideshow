# Python Slideshow Viewer

A Python slideshow viewer that supports static images (PNG, JPG, JPEG, non-animated WebP) and animated WebP.
Features include a borderless window, fullscreen mode, custom window size, recursive folder scanning, random order, and configurable duration per slide.

**Wildcards are supported** in folder/path arguments:
- `/path/to/folder/motor*` — all folders/files starting with `motor`
- `/path/to/folder/**/*motor*` — recursively match anything containing `motor` in the main folder, subfolders, and sub-subfolders

---

## Install

1. **Install tkinter**
```bash
# Arch / Manjaro
sudo pacman -S tk
# Debian / Ubuntu:  sudo apt install python3-tk
# Fedora:           sudo dnf install python3-tkinter
```

2. **Create a Python virtual environment**
```bash
python3 -m venv venv
```

3. **Activate the virtual environment**
```bash
source venv/bin/activate         # bash / zsh
source venv/bin/activate.fish    # fish
```

4. **Install required packages**
```bash
pip install --upgrade pip
pip install pillow
```

## Parameters

| Parameter      | Description                                                  | Default      |
| -------------- | ------------------------------------------------------------ | ------------ |
| `--folders`    | One or more folders/patterns to scan recursively for images  | **Required** |
| `--size`       | Window size in `WIDTHxHEIGHT` format (ignored in fullscreen) | `1700x1440`  |
| `--fullscreen` | Run fullscreen (ignores `--size`); exit with `Esc` or `q`    | `off`        |
| `--duration`   | Duration in seconds for static images                        | `4`          |
| `--randomize`  | Show slides in random order (`true` / `false`)               | `true`       |

## How to Use

1. **Navigate to the folder containing the script**
```bash
cd /path/to/slideshow
```

2. **Activate the Python virtual environment**
```bash
source venv/bin/activate
```

3. **Run the slideshow script**

Fullscreen, randomized, 3 seconds per static image:
```bash
python3 slideshow.py --fullscreen --duration 3 --folders /home/user/pics /mnt/media/images
```

Borderless window with a custom size, in order (no randomization):
```bash
python3 slideshow.py --size 1920x1080 --duration 5 --randomize false --folders /home/user/pics
```

Using a wildcard pattern to match many folders:
```bash
python3 slideshow.py --fullscreen --folders "/home/user/pics/**/*motor*"
```

## Notes
- Animated WebP plays at its full frame rate.
- Static images (PNG, JPG, JPEG, non-animated WebP) hold for the `--duration`.
- Slide order is randomized by default; pass `--randomize false` to keep folder order.
- In fullscreen mode, press `Esc` or `q` to quit.
