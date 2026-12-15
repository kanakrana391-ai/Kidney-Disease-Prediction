

import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("kidney_disease_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Kidney Disease Prediction",
    page_icon="🩺",
    layout="wide"
)

# Custom styling

# Custom styling
st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #F5F8FF, #EEF2FF);
}

/* Main content */
.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1200px;
}

/* Main heading */
h1 {
    color: #263B70 !important;
    font-size: 2.6rem !important;
    font-weight: 750 !important;
}

/* Subheadings */
h2, h3 {
    color: #344B80 !important;
}

/* Expandable sections */
div[data-testid="stExpander"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5FF;
    border-radius: 14px;
    margin-bottom: 16px;
    box-shadow: 0 3px 12px rgba(70, 100, 160, 0.06);
}

/* Input boxes */
div[data-baseweb="input"] {
    background-color: #F8FAFF;
    border-radius: 9px;
}

/* Select boxes */
div[data-baseweb="select"] {
    border-radius: 9px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #5271FF, #8067E8);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 0.7rem 1.5rem;
    font-weight: 650;
    transition: 0.2s ease;
}

/* Button hover */
.stButton > button:hover {
    background: #405DDB;
    color: white;
    border: none;
    transform: translateY(-2px);
}

/* Info message */
div[data-testid="stAlert"] {
    border-radius: 12px;
}

/* Divider */
hr {
    border-color: #DCE5FF;
}

</style>
""", unsafe_allow_html=True)


# Heading

# HERO HEADER
st.markdown("""
<div style="
    background: linear-gradient(120deg, #3156A5, #7189E8);
    padding: 35px;
    border-radius: 20px;
    margin-bottom: 25px;
    color: white;
    box-shadow: 0 8px 25px rgba(49,86,165,0.18);
">
    <div style="font-size: 42px;">🩺</div>
    <h1 style="
        color: white !important;
        font-size: 34px !important;
        margin-bottom: 8px;
    ">
        Kidney Disease Prediction System
    </h1>
    <p style="font-size: 17px; margin-bottom: 15px;">
        Machine Learning Based Healthcare Prediction Project
    </p>
    <span style="
        background: rgba(255,255,255,0.2);
        padding: 7px 14px;
        border-radius: 20px;
        font-size: 13px;
    ">
        AI & Machine Learning | Academic Project
    </span>
</div>
""", unsafe_allow_html=True)

st.info(
    "Educational demonstration only — this application "
    "is not a medical diagnostic tool."
)

st.divider()

st.subheader("📋 Patient Information")
st.caption(
    "Enter the available sample values in the four sections below."
)

st.subheader("Enter Patient Information")

# SECTION 1: BASIC INFORMATION
with st.expander("1. Basic Information", expanded=True):

    col1, col2, col3 = st.columns(3)

    with col1:
        age = st.number_input(
            "Age", min_value=1, max_value=120, value=48
        )

    with col2:
        bp = st.number_input(
            "Blood Pressure (bp)", value=80.0
        )

    with col3:
        sg = st.selectbox(
            "Specific Gravity (sg)",
            [1.005, 1.010, 1.015, 1.020, 1.025],
            index=3
        )

    col1, col2, col3 = st.columns(3)

    with col1:
        al = st.selectbox("Albumin (al)", [0, 1, 2, 3, 4, 5])

    with col2:
        su = st.selectbox("Sugar (su)", [0, 1, 2, 3, 4, 5])

    with col3:
        appet = st.selectbox("Appetite", ["good", "poor"])


# SECTION 2: BLOOD TEST DETAILS
with st.expander("2. Blood Test Details"):

    col1, col2 = st.columns(2)

    with col1:
        bgr = st.number_input(
            "Blood Glucose Random (bgr)", value=121.0
        )

        bu = st.number_input(
            "Blood Urea (bu)", value=36.0
        )

        sc = st.number_input(
            "Serum Creatinine (sc)", value=1.2
        )

        sod = st.number_input(
            "Sodium (sod)", value=138.0
        )

    with col2:
        pot = st.number_input(
            "Potassium (pot)", value=4.4
        )

        hemo = st.number_input(
            "Hemoglobin (hemo)", value=15.4
        )

        pcv = st.number_input(
            "Packed Cell Volume (pcv)", value=44.0
        )

        wbcc = st.number_input(
            "White Blood Cell Count (wbcc)", value=7800.0
        )

    rbcc = st.number_input(
        "Red Blood Cell Count (rbcc)", value=5.2
    )


# SECTION 3: URINE TEST DETAILS
with st.expander("3. Urine Test Details"):

    col1, col2 = st.columns(2)

    with col1:
        rbc = st.selectbox(
            "Red Blood Cells (rbc)",
            ["normal", "abnormal"]
        )

        pc = st.selectbox(
            "Pus Cells (pc)",
            ["normal", "abnormal"]
        )

    with col2:
        pcc = st.selectbox(
            "Pus Cell Clumps (pcc)",
            ["notpresent", "present"]
        )

        ba = st.selectbox(
            "Bacteria (ba)",
            ["notpresent", "present"]
        )


# SECTION 4: MEDICAL HISTORY
with st.expander("4. Medical History"):

    col1, col2 = st.columns(2)

    with col1:
        htn = st.selectbox("Hypertension (htn)", ["yes", "no"])

        dm = st.selectbox("Diabetes Mellitus (dm)", ["yes", "no"])

        cad = st.selectbox(
            "Coronary Artery Disease (cad)", ["yes", "no"]
        )

    with col2:
        pe = st.selectbox("Pedal Edema (pe)", ["yes", "no"])

        ane = st.selectbox("Anemia (ane)", ["yes", "no"])


# PREDICTION SECTION

# PREDICTION SECTION
st.divider()

st.subheader("🔍 Generate Prediction")
st.write("Click below to generate the model's educational output.")

if st.button(
    "Generate Prediction",
    type="primary",
    use_container_width=True
):

    input_data = pd.DataFrame([{
        "age": age,
        "bp": bp,
        "sg": sg,
        "al": al,
        "su": su,
        "rbc": rbc,
        "pc": pc,
        "pcc": pcc,
        "ba": ba,
        "bgr": bgr,
        "bu": bu,
        "sc": sc,
        "sod": sod,
        "pot": pot,
        "hemo": hemo,
        "pcv": pcv,
        "wbcc": wbcc,
        "rbcc": rbcc,
        "htn": htn,
        "dm": dm,
        "cad": cad,
        "appet": appet,
        "pe": pe,
        "ane": ane
    }])

    try:
        prediction = model.predict(input_data)[0]

        st.divider()
        st.subheader("📊 Prediction Result")

        if prediction == "ckd":
            st.markdown("""
            <div style="
                background: #FFF1F0;
                border: 1px solid #F5B8B5;
                border-radius: 16px;
                padding: 25px;
                text-align: center;
            ">
                <div style="font-size: 38px;">⚠️</div>
                <h2 style="color: #B42318;">
                    Model Output: CKD
                </h2>
                <p style="color: #71302B;">
                    The model classified this input as CKD.
                </p>
            </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown("""
            <div style="
                background: #ECFDF3;
                border: 1px solid #A6E4BC;
                border-radius: 16px;
                padding: 25px;
                text-align: center;
            ">
                <div style="font-size: 38px;">✓</div>
                <h2 style="color: #167647;">
                    Model Output: Not CKD
                </h2>
                <p style="color: #276749;">
                    The model classified this input as Not CKD.
                </p>
            </div>
            """, unsafe_allow_html=True)

        st.warning(
            "This is an educational machine learning output, "
            "not a medical diagnosis. It cannot confirm or "
            "rule out kidney disease. Consult a qualified "
            "healthcare professional for medical advice."
        )

    except Exception as e:
        st.error(f"Prediction error: {e}")
