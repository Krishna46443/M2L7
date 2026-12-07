# Import cv2 for image/video processing and numpy for numerical operations.
import cv2
import numpy as np

# Define a function "apply_filter" with parameters "image" and "ftype":
def apply_filter(image, ftype):
    """Apply  a filter to the image based on the filter type"""
    img = image.copy() #   - Make a copy of the input image.
    if ftype == "red_tint":
        img[:, :, 1] = img[:, :, 0] = 0  #   - Check "ftype" and apply the corresponding filter:
    elif ftype == "green_tint": #    * "red_tint": Zero out the green and blue channels.
        img[:, :, 0] = img[:, :, 2] = 0 #       * "green_tint": Zero out the blue and red channels.
    elif ftype == "blue_tint":#       * "blue_tint": Zero out the green and red channels.
        img[:, :, 1] = img[:, :, 2] = 0
    elif ftype == "sobel": #       * "sobel":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) #             - Convert image to grayscale.
        sx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3) #             - Compute Sobel gradients in x and y directions.
        sy = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)#             - Combine these gradients using a bitwise OR.
        sob = cv2.bitwise_or(sx.astype('uint8'), sy.astype('uint8'))
        img = cv2.cvtColor(sob, cv2.COLOR_GRAY2BGR) #             - Convert the result back to a BGR image.
    elif ftype == "canny": #       * "canny":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) #             - Convert image to grayscale.
        can = cv2.Canny(gray, 100, 200)#             - Apply Canny edge detection.
        img = cv2.cvtColor(can, cv2.COLOR_GRAY2BGR) #             - Convert the edge image to BGR.
    elif ftype == "cartoon": #       * "cartoon":
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) #             - Convert image to grayscale and apply median blur.
        gray = cv2.medianBlur(gray, 5)
        edges = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_MEAN_C, cv2.THRESH_BINARY, 9, 9)#             - Use adaptive thresholding to detect edges.
        color = cv2.bilateralFilter(image, 9, 300, 300)
        img = cv2.bitwise_and(color, color, mask=edges)#             - Smooth the original image using a bilateral filter.
#             - Combine the edge mask with the smoothed image.
    return img#   - Return the processed image.

def main(): # Define the main function:
    cap = cv2.VideoCapture(0) #   - Open the webcam using cv2.VideoCapture(0).
    if not cap.isOpened(): #   - If the camera fails to open, print an error and exit.
        print("Cannot open camera")
        return 
    ftype = "original"#   - Set a default filter type ("original").
    print("Keys: r=Red, g=Green, b=Blue, s=Sobel, c=Canny, t=Cartoon, q=Quit") #   - Print key instructions for selecting filters:
#         r: Red Tint, g: Green Tint, b: Blue Tint, s: Sobel, c: Canny, t: Cartoon, q: Quit.
    while True: #   - Start a loop to process frames:
        ret, frame = cap.read() #         * Capture a frame from the webcam.
        if not ret:#         * If the frame is not captured, print an error and exit the loop.
            print("Can't receive frame")
            break
        out = apply_filter(frame, ftype)#         * Apply the current filter to the frame by calling "apply_filter".
        cv2.imshow("Filter", out)#         * Display the filtered frame.
        key = cv2.waitKey(1) & 0xFF#         * Wait for a key press (with a short delay).
        if key == ord('r'): #         * Change the filter type based on the key pressed:
            ftype = "red_tint"
        elif key == ord('g'):
            ftype = "green_tint"
        elif key == ord('b'):
            ftype = "blue_tint"
        elif key == ord('s'):
            ftype = "sobel"
        elif key == ord('c'):
            ftype = "canny"
        elif key == ord('t'):
            ftype = "cartoon"
        elif key == ord('q'):
            break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
#               - Update to the corresponding filter if a valid key is pressed.
#               - Break the loop if 'q' is pressed.
#   - Release the webcam and close all OpenCV windows.

# Call the main function when the script is executed.
