import os

from PIL import Image

# 1. The Basic Color Key Mapping (RGBA format)
COLOR_MAP = {
    '.': (0, 0, 0, 0),  # Transparent
    'K': (0, 0, 0, 255),  # Black
    'W': (255, 255, 255, 255),  # White
    'A': (128, 128, 128, 255),  # Gray
    'R': (255, 0, 0, 255),  # Red
    'G': (0, 255, 0, 255),  # Green
    'B': (0, 0, 255, 255),  # Blue
    'Y': (255, 255, 0, 255),  # Yellow
    'O': (255, 165, 0, 255),  # Orange
    'P': (128, 0, 128, 255),  # Purple
    'N': (139, 69, 19, 255),  # Brown
    'C': (0, 255, 255, 255),  # Cyan
    'M': (255, 0, 255, 255)  # Magenta
}

# 2. Paste your text matrix here
MATRIX_TEXT = """
. . . . . . . K K . . . . . . .
. . . . . . K W A K . . . . . .
. . . . . . K W A K . . . . . .
. . . . . . K W A K . . . . . .
. . . . . . K W A K . . . . . .
. . . . . . K W A K . . . . . .
. . . . . . K W A K . . . . . .
. . . . . . K W A K . . . . . .
. . . . . . K W A K . . . . . .
. . . . K K K W A K K K . . . .
. . . K Y Y Y Y Y Y Y Y K . . .
. . . . K K K N N K K K . . . .
. . . . . . K N N K . . . . . .
. . . . . . K N N K . . . . . .
. . . . . . K R R K . . . . . .
. . . . . . . K K . . . . . . .
"""


def generate_pixel_art(matrix_string,
                       output_filename="output_sprite.png",
                       scale_factor=32):
    # Clean up the string and split into rows
    rows = matrix_string.strip().split('\n')

    # Determine grid size based on the matrix dimensions
    height = len(rows)
    width = len(rows[0].split())

    print(f"Detected {width}x{height} matrix. Generating image...")

    # Create the base 1:1 scale image
    base_img = Image.new("RGBA", (width, height))
    pixels = base_img.load()

    # Iterate through the matrix and plot pixels
    for y, row in enumerate(rows):
        tokens = row.split()
        for x, token in enumerate(tokens):
            # Default to transparent if the token isn't in the map
            pixels[x, y] = COLOR_MAP.get(token, (0, 0, 0, 0))

    # Scale up the image using Nearest Neighbor to keep pixels sharp
    final_width = width * scale_factor
    final_height = height * scale_factor
    scaled_img = base_img.resize((final_width, final_height),
                                 Image.Resampling.NEAREST)

    # Save the file
    scaled_img.save(output_filename)
    print(
        f"Success! Image saved as {output_filename} ({final_width}x{final_height})"
    )


if __name__ == "__main__":
    # Run the generator
    # Scale factor 32 means a 16x16 grid becomes a 512x512 image.
    generate_pixel_art(MATRIX_TEXT,
                       output_filename="my_pixel_art.png",
                       scale_factor=32)
