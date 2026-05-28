# ======================================================
# app.py
# ======================================================

import re
import streamlit as st
import plotly.express as px

from predict import (
    predict_email,
    predict_creditcard
)

from auth import (
    login_user,
    register_user
)

from accuracy import (
    EMAIL_METRICS,
    CREDIT_METRICS,
    URL_METRICS
)

# ======================================================
# PAGE CONFIG
# ======================================================

st.set_page_config(
    page_title="AI Fraud Detection System",
    page_icon="",
    layout="centered",
    initial_sidebar_state="expanded"
)

# ======================================================
# CUSTOM CSS
# ======================================================

st.markdown("""
<style>

.block-container {
    padding-top: 1rem !important;
}

header {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

.stApp {
    background-color: black;
    color: white;
}

section[data-testid="stSidebar"] {
    background-color: #050505 !important;
    border-right: 3px solid orange;
}

.sidebar-title {
    color: orange;
    font-size: 30px;
    font-weight: bold;
    margin-top: 15px;
    margin-bottom: 25px;
}

.main-title {
    font-size: 40px;
    font-weight: bold;
    color: orange;
    text-shadow: 0px 0px 10px orange;
}

.sub-title {
    font-size: 28px;
    font-weight: bold;
    color: orange;
    margin-bottom: 15px;
}

label {
    color: white !important;
    font-size: 18px !important;
    font-weight: bold !important;
}

.stTextInput input {
    background-color: #111111 !important;
    color: white !important;
    border: 2px solid orange !important;
    border-radius: 12px !important;
}

.stTextArea textarea {
    background-color: #111111 !important;
    color: white !important;
    border: 2px solid orange !important;
    border-radius: 12px !important;
}

.stSelectbox > div > div {
    background-color: #111111 !important;
    color: white !important;
    border: 2px solid orange !important;
    border-radius: 12px !important;
}

.stButton button {
    width: 220px;
    height: 55px;
    border-radius: 12px;
    border: none;
    background: linear-gradient(to right, #005bea, #00c6fb);
    color: white;
    font-size: 20px;
    font-weight: bold;
}

.stButton button:hover {
    box-shadow: 0px 0px 15px #00c6fb;
}

.metric-card {
    background-color: #111111;
    border: 2px solid orange;
    border-radius: 15px;
    padding: 20px;
    text-align: center;
    margin-bottom: 15px;
}

.metric-value {
    font-size: 28px;
    font-weight: bold;
    color: deepskyblue;
}

.metric-label {
    font-size: 18px;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ======================================================
# SESSION STATE
# ======================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

if "spam_count" not in st.session_state:
    st.session_state.spam_count = 0

if "safe_count" not in st.session_state:
    st.session_state.safe_count = 0

if "fraud_count" not in st.session_state:
    st.session_state.fraud_count = 0

if "legit_count" not in st.session_state:
    st.session_state.legit_count = 0

if "scam_url_count" not in st.session_state:
    st.session_state.scam_url_count = 0

if "safe_url_count" not in st.session_state:
    st.session_state.safe_url_count = 0

# ======================================================
# LOGIN PAGE
# ======================================================

if not st.session_state.logged_in:

    st.markdown("""
    <h1 style='
    text-align:center;
    color:orange;
    font-size:42px;
    text-shadow:0px 0px 5px orange;
    margin-bottom:40px;
    '>
    AI Based Fraud Detection System
    </h1>
    """, unsafe_allow_html=True)

    auth_option = st.selectbox(
        "Select Option",
        ["Login", "Signup"]
    )

    username = st.text_input("Username")

    password = st.text_input(
        "Password",
        type="password"
    )

    st.write("")

    # LOGIN

    if auth_option == "Login":

        if st.button("Login"):

            if login_user(username, password):

                st.session_state.logged_in = True
                st.session_state.username = username

                st.success("Login Successful")

                st.rerun()

            else:

                st.error("Invalid Username or Password")

    # SIGNUP

    else:

        if st.button("Create Account"):

            success = register_user(username, password)

            if success:

                st.success("Account Created Successfully")

            else:

                st.error("Username Already Exists")

# ======================================================
# MAIN DASHBOARD
# ======================================================

else:

    # ==================================================
    # SIDEBAR
    # ==================================================

    with st.sidebar:

        st.markdown("""
        <div class='sidebar-title'>
        Select Module
        </div>
        """, unsafe_allow_html=True)

        menu = st.selectbox(
            "",
            [
                "Spam Detection",
                "Credit Card Fraud Detection",
                "Scam URL Detection",
                "Contact"
            ]
        )

        st.write("")

        if st.button("Logout"):

            st.session_state.logged_in = False
            st.session_state.username = ""

            st.rerun()

    # ==================================================
    # MAIN TITLE
    # ==================================================

    st.markdown("""
    <div class='main-title'>
    AI Based Fraud Detection System
    </div>
    """, unsafe_allow_html=True)

    st.write(f"Welcome, {st.session_state.username}")

    st.markdown("---")

    # ======================================================
    # SPAM DETECTION
    # ======================================================

    if menu == "Spam Detection":

        st.markdown("""
        <div class='sub-title'>
        Email / SMS Spam Detection
        </div>
        """, unsafe_allow_html=True)

        st.markdown("##  Model Performance")

        metrics = EMAIL_METRICS

        cols = st.columns(4)

        metric_names = [
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"
        ]

        for col, metric_name in zip(cols, metric_names):

            with col:

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">
                    {metrics[metric_name]}%
                    </div>
                    <div class="metric-label">
                    {metric_name}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        message = st.text_area(
            "Enter Message",
            height=220
        )

        if st.button("Check Spam"):

            if message.strip() == "":

                st.warning("Please enter message")

            else:

                result = predict_email(message)

                if "Spam" in result:

                    st.error(result)
                    st.session_state.spam_count += 1

                else:

                    st.success(result)
                    st.session_state.safe_count += 1

        st.markdown("---")

        spam = st.session_state.spam_count
        safe = st.session_state.safe_count

        chart_data = {
            "Category": ["Fraud", "Legit"],
            "Count": [spam, safe]
        }

        fig = px.pie(
            chart_data,
            names="Category",
            values="Count",
            hole=0.5,
            color="Category",
            color_discrete_map={
                "Fraud": "red",
                "Legit": "deepskyblue"
            }
        )

        fig.update_layout(
            paper_bgcolor="black",
            plot_bgcolor="black",
            font=dict(
                color="white",
                size=18
            ),
            legend=dict(
                font=dict(
                    color="white",
                    size=18
                )
            )
        )

        fig.update_traces(
            textfont_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(" Fraud Messages", spam)

        with col2:
            st.metric(" Legit Messages", safe)

    # ======================================================
    # CREDIT CARD FRAUD DETECTION
    # ======================================================

    elif menu == "Credit Card Fraud Detection":

        st.markdown("""
        <div class='sub-title'>
         Credit Card Fraud Detection
        </div>
        """, unsafe_allow_html=True)

        st.markdown("##  Model Performance")

        metrics = CREDIT_METRICS

        cols = st.columns(4)

        metric_names = [
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"
        ]

        for col, metric_name in zip(cols, metric_names):

            with col:

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">
                    {metrics[metric_name]}%
                    </div>
                    <div class="metric-label">
                    {metric_name}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        input_data = st.text_area(
            "Transaction Features",
            height=220,
            placeholder="Enter 30 comma separated values..."
        )

        if st.button("Check Fraud"):

            try:

                values = [
                    float(x.strip())
                    for x in input_data.split(",")
                ]

                if len(values) != 30:

                    st.error("Please enter exactly 30 values")

                else:

                    result = predict_creditcard(values)

                    if "Fraud" in result:

                        st.error(result)
                        st.session_state.fraud_count += 1

                    else:

                        st.success(result)
                        st.session_state.legit_count += 1

            except:

                st.error("Invalid input")


        st.markdown("---")

        fraud = st.session_state.fraud_count
        legit = st.session_state.legit_count

        chart_data = {
            "Category": ["Fraud", "Legit"],
            "Count": [fraud, legit]
        }

        fig = px.pie(
            chart_data,
            names="Category",
            values="Count",
            hole=0.5,
            color="Category",
            color_discrete_map={
                "Fraud": "red",
                "Legit": "deepskyblue"
            }
        )

        fig.update_layout(
            paper_bgcolor="black",
            plot_bgcolor="black",
            font=dict(
                color="white",
                size=18
            ),
            legend=dict(
                font=dict(
                    color="white",
                    size=18
                )
            )
        )

        fig.update_traces(
            textfont_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(" Fraud Transactions", fraud)

        with col2:
            st.metric(" Legit Transactions", legit)

    # ======================================================
    # URL DETECTION
    # ======================================================

    elif menu == "Scam URL Detection":

        st.markdown("""
        <div class='sub-title'>
         Scam URL Detection
        </div>
        """, unsafe_allow_html=True)

        st.markdown("##  Model Performance")

        metrics = URL_METRICS

        cols = st.columns(4)

        metric_names = [
            "Accuracy",
            "Precision",
            "Recall",
            "F1 Score"
        ]

        for col, metric_name in zip(cols, metric_names):

            with col:

                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-value">
                    {metrics[metric_name]}%
                    </div>
                    <div class="metric-label">
                    {metric_name}
                    </div>
                </div>
                """, unsafe_allow_html=True)

        url = st.text_input("Enter URL")

        if st.button("Check URL"):

            if url.strip() == "":

                st.warning("Please enter URL")

            else:

                suspicious_keywords = [
                    "login",
                    "verify",
                    "bank",
                    "free",
                    "gift",
                    "bonus",
                    "crypto"
                ]

                suspicious_domains = [
                    ".xyz",
                    ".tk",
                    ".ru"
                ]

                is_scam = False

                for word in suspicious_keywords:

                    if word in url.lower():

                        is_scam = True

                for domain in suspicious_domains:

                    if domain in url.lower():

                        is_scam = True

                ip_pattern = r'http[s]?://\d+\.\d+\.\d+\.\d+'

                if re.match(ip_pattern, url):

                    is_scam = True

                if is_scam:

                    st.session_state.scam_url_count += 1

                    st.error(
                        " Suspicious URL Detected!"
                    )

                else:

                    st.session_state.safe_url_count += 1

                    st.success(
                        " URL appears safe"
                    )

        st.markdown("---")

        fraud = st.session_state.scam_url_count
        legit = st.session_state.safe_url_count

        chart_data = {
            "Category": ["Fraud", "Legit"],
            "Count": [fraud, legit]
        }

        fig = px.pie(
            chart_data,
            names="Category",
            values="Count",
            hole=0.5,
            color="Category",
            color_discrete_map={
                "Fraud": "red",
                "Legit": "deepskyblue"
            }
        )

        fig.update_layout(
            paper_bgcolor="black",
            plot_bgcolor="black",
            font=dict(
                color="white",
                size=18
            ),
            legend=dict(
                font=dict(
                    color="white",
                    size=18
                )
            )
        )

        fig.update_traces(
            textfont_color="white"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        col1, col2 = st.columns(2)

        with col1:
            st.metric(" Fraud URLs", fraud)

        with col2:
            st.metric(" Legit URLs", legit)

    # ======================================================
    # CONTACT PAGE
    # ======================================================

    elif menu == "Contact":

        st.markdown("""
        <div class='sub-title'>
         Contact Us
        </div>
        """, unsafe_allow_html=True)

        st.write("###  Developer Information")

        st.write("**Name:** Pranali Patil")
        st.write("**Project:** AI Based Fraud Detection System")
        st.write("**Email:** pranali@example.com")
        st.write("**Phone:** +91 9876543210")

        st.markdown("---")

        st.write("###  Send Message")

        contact_name = st.text_input("Your Name")

        contact_email = st.text_input("Your Email")

        contact_message = st.text_area(
            "Your Message",
            height=150
        )

        if st.button("Send Message"):

            if (
                contact_name.strip() == "" or
                contact_email.strip() == "" or
                contact_message.strip() == ""
            ):

                st.warning("Please fill all fields")

            else:

                st.success(" Message Sent Successfully")