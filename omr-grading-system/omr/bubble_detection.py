import cv2

def get_bubbles(thresh):

    contours = cv2.findContours(
        thresh,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )[0]

    bubbles=[]

    for c in contours:

        x,y,w,h = cv2.boundingRect(c)

        ratio = w/float(h)

        if 20<w<60 and 0.8<ratio<1.2:

            bubbles.append(c)

    return bubbles


def sort_questions(contours, options=4):

    contours = sorted(
        contours,
        key=lambda c:
        cv2.boundingRect(c)[1]
    )

    questions=[]

    for i in range(0,len(contours),options):

        row = contours[i:i+options]

        row = sorted(
            row,
            key=lambda c:
            cv2.boundingRect(c)[0]
        )

        questions.append(row)

    return questions