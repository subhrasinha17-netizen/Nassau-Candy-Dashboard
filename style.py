
import streamlit as st

def apply_custom_style():

    st.markdown("""
    <style>

    /* =================================
       MAIN BACKGROUND
    ================================= */

    .stApp {
        background:
        radial-gradient(circle at top right,
        #12395a 0%, transparent 35%),
        linear-gradient(
        135deg,
        #050b18 0%,
        #0b1930 50%,
        #06101f 100%
        );

        color: #ffffff;
    }

    /* =================================
       MAIN HEADINGS
    ================================= */

    h1 {
        color: #00f5ff !important;
        font-weight: 900 !important;
        text-shadow:
        0 0 5px #00f5ff,
        0 0 15px #00c8ff,
        0 0 30px #0077ff;

        animation: neonGlow 2s infinite alternate;
    }

    h2 {
        color: #00e5ff !important;
        text-shadow: 0 0 10px #008cff;
        font-weight: 800 !important;
    }

    h3 {
        color: #7df9ff !important;
        font-weight: 700 !important;
    }

    /* =================================
       NEON TITLE ANIMATION
    ================================= */

    @keyframes neonGlow {

        from {
            text-shadow:
            0 0 5px #00f5ff,
            0 0 10px #00c8ff;
        }

        to {
            text-shadow:
            0 0 10px #00f5ff,
            0 0 25px #00c8ff,
            0 0 45px #0077ff;
        }
    }

    /* =================================
       KPI METRIC CARDS
    ================================= */

    [data-testid="stMetric"] {

        background:
        linear-gradient(
        145deg,
        #102943,
        #0b1b31
        );

        border: 1px solid #00d9ff;

        border-radius: 15px;

        padding: 18px;

        box-shadow:
        0 0 8px rgba(0, 217, 255, 0.35),
        inset 0 0 12px rgba(0, 217, 255, 0.08);

        transition: all 0.3s ease;
    }

    [data-testid="stMetric"]:hover {

        transform: translateY(-6px);

        border-color: #00ffff;

        box-shadow:
        0 0 15px #00d9ff,
        0 0 30px rgba(0, 217, 255, 0.35);
    }

    [data-testid="stMetricLabel"] {
        color: #b7eaff !important;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #00f5ff !important;

        font-weight: 900 !important;

        text-shadow:
        0 0 8px #00d9ff;
    }

    /* =================================
       SIDEBAR DESIGN
    ================================= */

    section[data-testid="stSidebar"] {

        background:
        linear-gradient(
        180deg,
        #071426,
        #102b48,
        #071426
        );

        border-right: 1px solid #00d9ff;
    }

    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {

        color: #00f5ff !important;

        text-shadow: 0 0 8px #00c8ff;
    }

    /* =================================
       BUTTON DESIGN
    ================================= */

    .stButton > button,
    .stDownloadButton > button {

        background:
        linear-gradient(
        90deg,
        #006b85,
        #00bcd4
        );

        color: white !important;

        border: 1px solid #00f5ff;

        border-radius: 10px;

        font-weight: 700;

        padding: 9px 20px;

        box-shadow:
        0 0 8px rgba(0, 245, 255, 0.4);

        transition: all 0.3s ease;
    }

    .stButton > button:hover,
    .stDownloadButton > button:hover {

        background:
        linear-gradient(
        90deg,
        #00bcd4,
        #0077ff
        );

        box-shadow:
        0 0 15px #00f5ff,
        0 0 25px #0077ff;

        transform: scale(1.04);
    }

    /* =================================
       TABS DESIGN
    ================================= */

    .stTabs [data-baseweb="tab-list"] {

        gap: 12px;

        background: #0b1930;

        padding: 10px;

        border-radius: 12px;

        border: 1px solid #174b68;
    }

    .stTabs [data-baseweb="tab"] {

        background: #102943;

        color: #a9eaff;

        border-radius: 8px;

        font-weight: 700;
    }

    .stTabs [aria-selected="true"] {

        background: #007f95 !important;

        color: white !important;

        box-shadow: 0 0 12px #00d9ff;
    }

    /* =================================
       CHART CONTAINERS
    ================================= */

    div[data-testid="stPlotlyChart"] {

        background:
        linear-gradient(
        145deg,
        #0c1c32,
        #102943
        );

        border: 1px solid #087f9c;

        border-radius: 15px;

        padding: 10px;

        box-shadow:
        0 0 10px rgba(0, 217, 255, 0.12);

        transition: all 0.3s ease;
    }

    div[data-testid="stPlotlyChart"]:hover {

        border-color: #00f5ff;

        box-shadow:
        0 0 15px rgba(0, 245, 255, 0.4);
    }

    /* =================================
       INPUT BOXES
    ================================= */

    .stSelectbox div[data-baseweb="select"] > div,
    .stTextInput input,
    .stNumberInput input {

        background: #102943 !important;

        color: white !important;

        border: 1px solid #00aacc !important;

        border-radius: 8px !important;
    }

    /* =================================
       SLIDER
    ================================= */

    .stSlider [data-baseweb="slider"] {

        accent-color: #00f5ff;
    }

    /* =================================
       DATAFRAME
    ================================= */

    div[data-testid="stDataFrame"] {

        border: 1px solid #00bcd4;

        border-radius: 12px;

        overflow: hidden;

        box-shadow: 0 0 10px rgba(0, 217, 255, 0.15);
    }

    /* =================================
       EXPANDER
    ================================= */

    .streamlit-expanderHeader {

        background: #102943;

        color: #00e5ff;

        border: 1px solid #087f9c;

        border-radius: 8px;
    }

    /* =================================
       DIVIDER
    ================================= */

    hr {

        border: none;

        height: 1px;

        background:
        linear-gradient(
        90deg,
        transparent,
        #00f5ff,
        #0077ff,
        transparent
        );

        box-shadow: 0 0 8px #00d9ff;
    }

    /* =================================
       ACTIVE STATUS INDICATOR
    ================================= */

    .active-status {

        display: inline-block;

        padding: 8px 15px;

        background: #092b32;

        color: #00ffb3;

        border: 1px solid #00ffb3;

        border-radius: 20px;

        font-weight: bold;

        box-shadow: 0 0 10px rgba(0, 255, 179, 0.4);

        animation: pulse 1.8s infinite;
    }

    @keyframes pulse {

        0% {
            box-shadow: 0 0 5px #00ffb3;
        }

        50% {
            box-shadow: 0 0 18px #00ffb3;
        }

        100% {
            box-shadow: 0 0 5px #00ffb3;
        }
    }

    /* =================================
       GENERAL TEXT
    ================================= */

    p, li, label {

        color: #d7eaff;
    }

    /* =================================
       SMOOTH SCROLL
    ================================= */

    html {
        scroll-behavior: smooth;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="active-status">
        ● DASHBOARD ACTIVE | INTERACTIVE ANALYTICS
    </div>
    """, unsafe_allow_html=True)
