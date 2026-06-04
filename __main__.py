from PIL import Image
import os

# 1. The Basic Color Key Mapping (RGBA format)
COLOR_MAP = {
    '.': (0, 0, 0, 0),          # Transparent
    'K': (0, 0, 0, 255),        # Black
    'W': (255, 255, 255, 255),  # White
    'A': (128, 128, 128, 255),  # Gray
    'R': (255, 0, 0, 255),      # Red
    'G': (0, 255, 0, 255),      # Green
    'B': (0, 0, 255, 255),      # Blue
    'Y': (255, 255, 0, 255),    # Yellow
    'O': (255, 165, 0, 255),    # Orange
    'P': (128, 0, 128, 255),    # Purple
    'N': (139, 69, 19, 255),    # Brown
    'C': (0, 255, 255, 255),    # Cyan
    'M': (255, 0, 255, 255)     # Magenta
}
# Create an array of your individual text frames
FRAMES = [
    """. . . . . . . . . . R R R R R R R R R R . . . . . . . . . . . .
. . . . . . . . . . R R R R R R R R R R . . . . . . . . . . . .
. . . . . . . . R R R R R R R R R R R R R R R R R R . . . . . .
. . . . . . . . R R R R R R R R R R R R R R R R R R . . . . . .
. . . . . . . . N N N N N N O O O O N N O O . . . . . . . . . .
. . . . . . . . N N N N N N O O O O N N O O . . . . . . . . . .
. . . . . . N N O O N N O O O O O O N N O O O O O O . . . . . .
. . . . . . N N O O N N O O O O O O N N O O O O O O . . . . . .
. . . . . . N N O O N N N N O O O O O O N N N N N N O O . . . .
. . . . . . N N O O N N N N O O O O O O N N N N N N O O . . . .
. . . . . . N N N N O O O O O O O O O O . . . . . . . . . . . .
. . . . . . N N N N O O O O O O O O O O . . . . . . . . . . . .
. . . . . . . . . . O O O O O O O O O O O O O O . . . . . . . .
. . . . . . . . . . O O O O O O O O O O O O O O . . . . . . . .
. . . . . . . . R R R R B B R R R R R R . . . . . . . . . . . .
. . . . . . . . R R R R B B R R R R R R . . . . . . . . . . . .
. . . . . . R R R R R R B B R R R R B B R R R R R R . . . . . .
. . . . . . R R R R R R B B R R R R B B R R R R R R . . . . . .
. . . . R R R R R R R R B B B B B B B B R R R R R R R R . . . .
. . . . R R R R R R R R B B B B B B B B R R R R R R R R . . . .
. . . . O O O O R R B B Y Y B B B B Y Y B B R R O O O O . . . .
. . . . O O O O R R B B Y Y B B B B Y Y B B R R O O O O . . . .
. . . . O O O O O O B B B B B B B B B B B B O O O O O O . . . .
. . . . O O O O O O B B B B B B B B B B B B O O O O O O . . . .
. . . . O O O O B B B B B B B B B B B B B B B B O O O O . . . .
. . . . O O O O B B B B B B B B B B B B B B B B O O O O . . . .
. . . . . . . . B B B B B B . . . . B B B B B B . . . . . . . .
. . . . . . . . B B B B B B . . . . B B B B B B . . . . . . . .
. . . . . . N N N N N N . . . . . . . . N N N N N N . . . . . .
. . . . . . N N N N N N . . . . . . . . N N N N N N . . . . . .
. . . . N N N N N N N N . . . . . . . . N N N N N N N N . . . .
. . . . N N N N N N N N . . . . . . . . N N N N N N N N . . . .""",
]

def generate_sprite_sheet(frame_list, output_filename="mario_spritesheet.png", scale_factor=4):
    # Parse all frames into a list of 2D arrays (rows of pixels)
    parsed_frames = []
    for frame in frame_list:
        rows = frame.strip().split('\n')
        parsed_frames.append([row.split() for row in rows])
        
    frame_height = len(parsed_frames[0])
    frame_width = len(parsed_frames[0][0])
    total_width = frame_width * len(parsed_frames)
    
    # Create the wide 128x32 base image
    base_img = Image.new("RGBA", (total_width, frame_height))
    pixels = base_img.load()
    
    # Draw each frame side-by-side
    for frame_index, frame_data in enumerate(parsed_frames):
        x_offset = frame_index * frame_width
        for y, row in enumerate(frame_data):
            for x, token in enumerate(row):
                pixels[x + x_offset, y] = COLOR_MAP.get(token, (0, 0, 0, 0))
                
    # Scale it up (e.g., factor of 4 turns 128x32 into 512x128)
    final_width = total_width * scale_factor
    final_height = frame_height * scale_factor
    scaled_img = base_img.resize((final_width, final_height), Image.Resampling.NEAREST)
    
    scaled_img.save(output_filename)
    print(f"Sprite sheet saved as {output_filename} ({final_width}x{final_height})")

if __name__ == "__main__":
    generate_sprite_sheet(FRAMES, scale_factor=4)
