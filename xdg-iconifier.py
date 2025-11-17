#!/usr/bin/env python3
import argparse
from pathlib import Path
import os
import sys

from PIL import Image

ICON_SIZES = [
    256,
    128,
    64,
    48,
    32,
    16,
]


def main():
    parser = argparse.ArgumentParser(
        prog="xdg-iconifier",
        description="Makes icons for XDG desktop applications and installs them",
        epilog="By Gustavo Moitinho Trindade"
    )

    home_dir = os.getenv("HOME")

    parser.add_argument("source_icon")
    parser.add_argument("-d", "--directory", help="XDG icons destination directory for the instalation", default=f"{home_dir}/.local/share/icons")
    parser.add_argument("-n", "--name", help="Name for the icon file", required=True)

    args = parser.parse_args()

    source_icon_path = Path(args.source_icon)
    if not source_icon_path.exists() or not source_icon_path.is_file():
        print(f"{source_icon_path} is not a file or does not exist", file=sys.stderr)
        sys.exit(1)

    out_dir_path = Path(args.directory)
    if not out_dir_path.exists() or not out_dir_path.is_dir():
        print(f"{out_dir_path} is not a directory or does not exist", file=sys.stderr)
        sys.exit(1)

    name = args.name
    if len(name) < 1:
        print("Name cannot be empty")
        sys.exit(1)

    try:
        icon = Image.open(source_icon_path)
    except Exception as e:
        print(f"Failed to load image {source_icon_path}: ", e, file=sys.stderr)
        sys.exit(1)

    try:
        os.makedirs(out_dir_path.joinpath("hicolor"), exist_ok=True)
    except Exception as e:
        print("Failed to create or check existence of hicolor directory: ", e, file=sys.stderr)
        sys.exit(1)

    for size in ICON_SIZES:
        try:
            size_out_dir = out_dir_path.joinpath("hicolor").joinpath(f"{size}x{size}").joinpath("apps")
            os.makedirs(size_out_dir, exist_ok=True)

            to_save = resize_square(icon, size)
            to_save.save(size_out_dir.joinpath(f"{name}.png"))
        except Exception as e:
            print(f"Failed to save image with size {size}: ", e, file=sys.stderr)


def resize_square(image: Image, px_size: int) -> Image:
    if image.size[0] == px_size and image.size[1] == px_size:
        return image

    return image.resize((px_size, px_size), Image.Resampling.LANCZOS)


if __name__ == "__main__":
    main()
