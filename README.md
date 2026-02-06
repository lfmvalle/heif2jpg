# heif2jpg

This script converts HEIC format images (usually used by Apple in their products) to JPG format.

The script reads all supported files in the input folder, saving the JPG files in the output folder.

> Make sure to change the `INPUT_FOLDER` and `OUTPUT_FOLDER` path variables inside the [main.py](main.py).

Supported file types (in theory):
- .heif (tested)
- .heifs
- .heic
- .heics
- .hif