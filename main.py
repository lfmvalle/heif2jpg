from pathlib import Path
from PIL import Image
import pillow_heif

import text_style


class NoFilesFoundError(Exception):
    ...


# Register the HEIF plugin for Pillow
pillow_heif.register_heif_opener(thumbnails=False)

# Global variables
INPUT_FOLDER = Path('input').absolute()
OUTPUT_FOLDER = Path('output').absolute()

def get_output_path(filename: str) -> Path:
    output = OUTPUT_FOLDER.joinpath(f"{filename}.jpg")
    # Rename the output file to avoid overwritting existing files
    c = 1
    while True:
        if not output.exists():
            break
        output = OUTPUT_FOLDER.joinpath(f"{filename}-{c}.jpg")
        c += 1
    return output

def convert(filepath: Path):
    filename = filepath.name.split(".")[0]
    print(f"Converting {text_style.ITALIC}{filename}{text_style.NONE}...", end=" ", flush=False)
    try:
        im = Image.open(filepath)
        im.save(get_output_path(filename), "JPEG")
        print(f"{text_style.GREEN}Done!{text_style.NONE}")
    except:
        print(f"{text_style.RED}Failed!{text_style.NONE}")

def get_files() -> list[Path]:
    files = [Path(file).absolute()
             for file in INPUT_FOLDER.iterdir()
             if str(file).lower().endswith(('.heif', '.heifs', '.heic', '.heics', '.hif'))]
    if len(files) == 0:
        raise NoFilesFoundError
    return files

def main() -> None:
    # Get files in input folder
    files = get_files()

    # Convert files
    print(f"{text_style.BOLD}There are {len(files)} HEIF files to be converted.{text_style.NONE}")
    for file in files:
        convert(file)
    print(f"{text_style.BOLD}Job done!{text_style.NONE}")


if __name__ == '__main__':
    try:
        main()
    except NoFilesFoundError:
        print(f"{text_style.RED}No HEIF files were found in the input folder.{text_style.NONE}\nSupported types are:\n{text_style.BOLD}\t*.heif\t*.heifs\n\t*.heic\t*.heics\n\t*.hif{text_style.NONE}")
