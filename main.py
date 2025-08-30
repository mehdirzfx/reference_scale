# Author : Mehdi Rezaei Far
# Date : 30 Aug 2025

import cv2


points = []

def click_event(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        points.append((x, y))
        print(f"Point selected: ({x}, {y})")

def get_points(img, num_points, message):
    global points
    points = []
    cv2.imshow("Select Points", img)
    cv2.setMouseCallback("Select Points", click_event)
    print(message)
    
    while True:
        cv2.waitKey(1)
        if len(points) >= num_points:
            break
    return points


img = cv2.imread(str(input("Enter File name : ")))


ref_points = get_points(img, 2, "Step 1: Select TWO points for the reference object (e.g., the phone edges).")
(x1, y1), (x2, y2) = ref_points
ref_pixels = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5

real_size = float(input("Enter the REAL size of the reference object (in cm): "))
scale = real_size / ref_pixels
print(f"Scale factor: {scale:.4f} cm/pixel")

# Step 2: Target object
target_points = get_points(img, 2, "Step 2: Select TWO points for the target object (e.g., person’s height).")
(x3, y3), (x4, y4) = target_points
target_pixels = ((x4 - x3) ** 2 + (y4 - y3) ** 2) ** 0.5
target_size = target_pixels * scale

print(f"Measured size of target object: {target_size:.2f} cm")

cv2.destroyAllWindows()
