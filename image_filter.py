import cv2

img = cv2.imread("Harshal.jfif")

#resizing image
resized = cv2.resize(img, (400,300))

#grayscale conversion
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

#hue saturation value (hsv) image
hsv = cv2.cvtColor(resized, cv2.COLOR_BGR2HSV)

#threshold image
gray_for_bw = cv2.cvtColor(resized,cv2.COLOR_BGR2GRAY)
__,bw = cv2.threshold(gray_for_bw,127, 255, cv2.THRESH_BINARY)

cv2.imshow("Hardik Pandya", resized)
cv2.imshow("Gray Image", gray)
cv2.imshow("HSV Image", hsv)
cv2.imshow("BW Image", bw)


cv2.waitKey(0)