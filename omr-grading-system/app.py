import streamlit as st
import numpy as np
import cv2
import pandas as pd
from PIL import Image
import matplotlib.pyplot as plt

from omr.preprocess import preprocess
from omr.bubble_detection import get_bubbles, sort_questions
from omr.grading import get_answers, grade_sheet
from omr.excel_export import save_to_excel, load_excel, clear_excel

st.set_page_config(layout="wide")

st.title("OMR MCQ Auto Grading System")

tab1, tab2 = st.tabs([
    "Upload Master Key",
    "Grade Students"
])

################################
# MASTER KEY
################################

with tab1:

    st.header("Upload Master Answer Sheet")

    file = st.file_uploader(
        "Upload Answer Key",
        type=["jpg","png"]
    )

    if file:

        img=np.array(Image.open(file))

        warped, thresh = preprocess(img)

        bubbles = get_bubbles(thresh)

        questions = sort_questions(bubbles)

        answer_key = get_answers(thresh,questions)

        st.session_state["answer_key"]=answer_key

        st.image(thresh)

        st.success("Answer key saved")

################################
# STUDENT SHEETS
################################

with tab2:

    st.header("Upload Student Sheets")

    if "answer_key" not in st.session_state:

        st.warning("Upload answer key first")

    else:

        n = st.number_input(
            "Number of students",
            1,
            50,
            1
        )

        for i in range(n):

            st.subheader(f"Student {i+1}")

            col1,col2 = st.columns(2)

            with col1:

                sid = st.text_input(
                    "Student ID",
                    key=f"id{i}"
                )

            with col2:

                file = st.file_uploader(
                    "Upload Sheet",
                    type=["jpg","png"],
                    key=f"file{i}"
                )

            if file and sid:

                img=np.array(Image.open(file))

                warped, thresh = preprocess(img)

                bubbles = get_bubbles(thresh)

                questions = sort_questions(bubbles)

                score,graded = grade_sheet(

                    thresh,
                    questions,
                    st.session_state["answer_key"]

                )

                save_to_excel(sid,score)

                st.image(
                    graded,
                    caption=f"{sid} Score: {score}"
                )

                st.success("Saved")

################################
# DASHBOARD
################################

st.divider()

st.header("Dashboard")

df = load_excel()

if not df.empty:

    scores=df["Score"]

    col1,col2,col3 = st.columns(3)

    col1.metric(
        "Average",
        round(scores.mean(),2)
    )

    col2.metric(
        "Highest",
        scores.max()
    )

    col3.metric(
        "Lowest",
        scores.min()
    )

    fig=plt.figure()

    plt.hist(scores)

    plt.xlabel("Score")

    plt.ylabel("Students")

    st.pyplot(fig)

################################
# DOWNLOAD
################################

st.divider()

st.header("Download Results")

if not df.empty:

    excel_file="results/results.xlsx"

    with open(excel_file,"rb") as f:

        data=f.read()

    if st.download_button(

        "Download Excel",
        data,
        "results.xlsx"

    ):

        clear_excel()

        st.success("Excel cleared")