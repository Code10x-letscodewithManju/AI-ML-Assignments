# import cv2

# # Load image
# image = cv2.imread("image1.png")

# if image is None:
#     print("Error: Image not found!")
# else:
#     # Show original image
#     cv2.imshow("Original Image", image)

#     # Convert to grayscale
#     gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
#     cv2.imshow("Grayscale Image", gray)

#     # Apply blur
#     blur = cv2.GaussianBlur(image, (7, 7), 0)
#     cv2.imshow("Blurred Image", blur)

#     # Edge detection
#     edges = cv2.Canny(image, 100, 200)
#     cv2.imshow("Edge Detection", edges)

#     print("Processing Done. Press any key to close images.")

#     cv2.waitKey(0)
#     cv2.destroyAllWindows()