import cv2
import numpy as np

img = cv2.imread('leafdd.jfif')
resized_img = cv2.resize(img, (200, 200))
hsv = cv2.cvtColor(resized_img, cv2.COLOR_BGR2HSV)

lower = np.array([20, 100, 100])
upper = np.array([40, 255, 255])
mask = cv2.inRange(hsv, lower, upper)

disease_area = cv2.bitwise_and(resized_img, resized_img, mask=mask)
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
output = resized_img.copy()
cv2.drawContours(output, contours, -1, (0, 0, 255), 3)

cv2.imshow('Original Leaf', resized_img)
cv2.imshow('Mask_Disease_Detection', mask)
cv2.imshow('Detected_Disease_Area', disease_area)
cv2.imshow('Contours', output)

cv2.waitKey(0)
cv2.destroyAllWindows()
