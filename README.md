# HEIC Image Converter
A simple GUI tool that batch-converts Apple HEIC images to JPEG or PNG.

## Why
iPhones save photos in HEIC format, which doesn't open easily on many Windows programs and websites. This tool converts a whole folder of them at once, with no command line needed.

## Features
- Simple click-through interface (no coding required to use)
- Batch-converts an entire folder at once
- Choose JPEG or PNG output
- Lets you pick separate input and output folders
- Skips non-HEIC files automatically
- Reports how many files were converted

## Requirements
- Python 3
- Pillow
- pillow-heif

Install dependencies:
```
pip install pillow pillow-heif
```

## How to Run
```
python heic-image-converter.py
```
Then follow the prompts: select your image folder, choose where to save, and pick JPEG or PNG.

## Built With
Python · Pillow · pillow-heif · tkinter
