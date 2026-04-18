import cv2
import imutils
from imutils.perspective import four_point_transform

def preprocess(image):

    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    blur = cv2.GaussianBlur(gray,(5,5),0)

    edges = cv2.Canny(blur,75,200)

    contours = cv2.findContours(
        edges,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    contours = imutils.grab_contours(contours)

    contours = sorted(
        contours,
        key=cv2.contourArea,
        reverse=True
    )

    doc = None

    for c in contours:

        peri = cv2.arcLength(c,True)

        approx = cv2.approxPolyDP(
            c,
            0.02*peri,
            True
        )

        if len(approx)==4:
            doc = approx
            break

    warped = four_point_transform(
        gray,
        doc.reshape(4,2)
    )

    thresh = cv2.threshold(
        warped,
        0,
        255,
        cv2.THRESH_BINARY_INV |
        cv2.THRESH_OTSU
    )[1]

    return warped, thresh