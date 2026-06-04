import argparse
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


def generate_sprite_sheet(frame_list,
                          output_filename="mario_spritesheet.png",
                          scale_factor=4):
    # Parse all frames into a list of 2D arrays (rows of pixels)
    parsed_frames = []
    for frame in frame_list:
        # Skip any empty frames resulting from extra newlines
        if not frame.strip():
            continue

        rows = frame.strip().split('\n')
        parsed_frames.append([row.split() for row in rows])

    if not parsed_frames:
        print("No valid frames found to process.")
        return

    frame_height = len(parsed_frames[0])
    frame_width = len(parsed_frames[0][0])
    total_width = frame_width * len(parsed_frames)

    # Create the wide base image
    base_img = Image.new("RGBA", (total_width, frame_height))
    pixels = base_img.load()

    # Draw each frame side-by-side
    for frame_index, frame_data in enumerate(parsed_frames):
        x_offset = frame_index * frame_width
        for y, row in enumerate(frame_data):
            for x, token in enumerate(row):
                # Using a fallback to transparent if the row is short or token is unknown
                try:
                    pixels[x + x_offset, y] = COLOR_MAP.get(token, (0, 0, 0, 0))
                except IndexError:
                    pass

    # Scale it up
    final_width = total_width * scale_factor
    final_height = frame_height * scale_factor
    scaled_img = base_img.resize((final_width, final_height),
                                 Image.Resampling.NEAREST)

    scaled_img.save(output_filename)
    print(
        f"Sprite sheet saved as {output_filename} ({final_width}x{final_height})"
    )


if __name__ == "__main__":
    # Set up command line argument parsing
    parser = argparse.ArgumentParser(
        description="Generate a sprite sheet from a text file of frames.")
    parser.add_argument(
        "input_file",
        help=
        "Path to the text file containing frames (separated by blank lines).")
    parser.add_argument("-o",
                        "--output",
                        default="mario_spritesheet.png",
                        help="Output filename (default: mario_spritesheet.png)")
    parser.add_argument("-s",
                        "--scale",
                        type=int,
                        default=4,
                        help="Scale factor for the final image (default: 4)")

    args = parser.parse_args()

    # Verify the file exists before attempting to read
    if not os.path.exists(args.input_file):
        print(f"Error: The file '{args.input_file}' does not exist.")
        exit(1)

    # Read the file and split by double newlines (blank lines)
    with open(args.input_file, 'r') as f:
        content = f.read()

    # Splitting by '\n\n' divides the string at every blank line
    frames = content.split('\n\n')

    generate_sprite_sheet(frames,
                          output_filename=args.output,
                          scale_factor=args.scale)
