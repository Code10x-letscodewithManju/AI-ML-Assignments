import cv2

# Load image (make sure image is in same folder)
image = cv2.imread("E:\SuperMentr Assignments\Assignment-20-Image as Numbers\image.png")

# Check if image loaded
if image is None:
    print("Error: Image not found!")
else:
    print("Image Loaded Successfully\n")

    # Print shape
    print("Image Shape (Height, Width, Channels):", image.shape)

    # Print number of channels
    print("Number of Channels:", image.shape[2])

    # Print pixel value at (0,0)
    print("Sample Pixel Value at (0,0):", image[0, 0])

    print("\n--- Explanation ---")
    print("1. An image is stored as a matrix of numbers.")
    print("2. Shape represents height, width, and color channels.")
    print("3. Each pixel contains color values.")
    print("4. Channels represent colors like Blue, Green, Red (BGR in OpenCV).")





# Image Loaded Successfully

# Image Shape (Height, Width, Channels): (1333, 2000, 3)
# Number of Channels: 3
# Sample Pixel Value at (0,0): [132 190 249]

# --- Explanation ---
# 1. An image is stored as a matrix of numbers.
# 2. Shape represents height, width, and color channels.
# 3. Each pixel contains color values.
# 4. Channels represent colors like Blue, Green, Red (BGR in OpenCV).
