from PIL import Image
import numpy as np
import struct

# 1. LOAD THE STEGO IMAGE

image = Image.open("image_stego.png").convert("RGB")
pixels = np.array(image)

flat_pixels = pixels.flatten()

print("Stego image loaded:", image.size)

# 2. EXTRACT THE LENGTH HEADER

# Read the first 32 LSBs
header_bits = ''.join(
    str(int(value) & 1)
    for value in flat_pixels[:32]
)

# Convert binary header to an integer
header_bytes = bytes(
    int(header_bits[i:i+8], 2)
    for i in range(0, 32, 8)
)

message_length = struct.unpack(">I", header_bytes)[0]

print("Secret message length:", message_length, "bytes")

# 3. EXTRACT THE SECRET MESSAGE

total_bits = 32 + message_length * 8

if total_bits > len(flat_pixels):
    raise ValueError("Invalid image or corrupted hidden data!")

message_bits = ''.join(
    str(int(value) & 1)
    for value in flat_pixels[32:total_bits]
)

# Convert bits to bytes
secret_data = bytes(
    int(message_bits[i:i+8], 2)
    for i in range(0, len(message_bits), 8)
)

# 4. SAVE THE EXTRACTED TEXT FILE

with open("secret_extracted.txt", "wb") as file:
    file.write(secret_data)

print("\n========== RESULTS ==========")
print("Extracted message:", secret_data.decode("utf-8"))
print("Output file: secret_extracted.txt")
print("Extraction completed successfully!")
