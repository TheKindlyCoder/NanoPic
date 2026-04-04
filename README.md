# NanoPic

NanoPic is a lightweight Python utility for compressing individual PNG and JPEG images.

It currently uses:

- **PNG:** `pngquant` for lossy quantization, then `oxipng` for final optimization
- **JPEG/JPG:** `jpegoptim` for metadata stripping and lossy recompression

The script prompts for a single image path, creates an optimized copy in the same directory, and keeps the original file unchanged.

---

## Features

- Compresses **PNG**, **JPG**, and **JPEG** files
- Saves the optimized file next to the original
- Uses a PNG pipeline of `pngquant` + `oxipng`
- Uses `jpegoptim` for JPEG optimization
- Strips unnecessary metadata from output files
- Simple interactive workflow

---
