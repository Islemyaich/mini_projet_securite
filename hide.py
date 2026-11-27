from PIL import Image
import numpy as np
import struct
import os

# 1. LOAD THE ORIGINAL IMAGE

image = Image.open("image.png").convert("RGB")
pixels = np.array(image)

print("Original image loaded:", image.size)

# 2. READ THE SECRET TEXT FILE

with open("secret.txt", "rb") as file:
    secret_data = file.read()

print("Secret file loaded successfully!")
print("Secret content:", secret_data.decode("utf-8"))

# 3. CONVERT MESSAGE TO BINARY

# Encode the length on 32 bits (big-endian)
length_header = struct.pack(">I", len(secret_data))

# Header + secret file bytes
payload = length_header + secret_data

# Convert every byte into 8 bits
bits = ''.join(format(byte, '08b') for byte in payload)

print("Secret size:", len(secret_data), "bytes")
print("Total bits to hide:", len(bits))

# 4. PREPARE IMAGE PIXELS

flat_pixels = pixels.flatten()

# Check image capacity
if len(bits) > len(flat_pixels):
    raise ValueError("Image too small! Use a larger PNG image.")

# 5. HIDE DATA USING LSB

for i, bit in enumerate(bits):
    flat_pixels[i] = (int(flat_pixels[i]) & 254) | int(bit)

print("Secret message embedded successfully!")

# 6. RECONSTRUCT AND SAVE STEGO IMAGE

stego_pixels = flat_pixels.reshape(pixels.shape)

stego_image = Image.fromarray(
    stego_pixels.astype(np.uint8)
)

stego_image.save("image_stego.png", format="PNG")

print("\n========== RESULTS ==========")
print("Original image: image.png")
print("Stego image: image_stego.png")
print("Hidden file: secret.txt")
print("Embedding completed successfully!")
