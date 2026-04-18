import cv2
import numpy as np

def get_answers(thresh,questions):

    answers={}

    for q_index,q in enumerate(questions):

        bubbled=None

        for i,c in enumerate(q):

            mask=np.zeros(thresh.shape,dtype="uint8")

            cv2.drawContours(
                mask,
                [c],
                -1,
                255,
                -1
            )

            total=cv2.countNonZero(
                cv2.bitwise_and(
                    thresh,
                    thresh,
                    mask=mask
                )
            )

            if bubbled is None or total>bubbled[0]:

                bubbled=(total,i)

        answers[q_index]=bubbled[1]

    return answers


def grade_sheet(thresh,questions,key):

    score=0

    output=cv2.cvtColor(
        thresh,
        cv2.COLOR_GRAY2BGR
    )

    answers=get_answers(thresh,questions)

    for q,correct in key.items():

        student=answers[q]

        color=(0,0,255)

        if student==correct:

            color=(0,255,0)

            score+=1

        cv2.drawContours(
            output,
            [questions[q][student]],
            -1,
            color,
            3
        )

        cv2.drawContours(
            output,
            [questions[q][correct]],
            -1,
            (0,255,0),
            2
        )

    return score, output