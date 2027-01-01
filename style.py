
import streamlit as st


def apply_custom_style():

    st.markdown("""
    <style>

    /* MAIN BACKGROUND */
    .stApp {
        background: linear-gradient(
            135deg,
            #07111f,
            #101d32,
            #172942
        );
        color: #ffffff;
    }

    /* MAIN CONTENT */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1500px;
    }

    /* HEADINGS */
    h1, h2, h3, h4 {
        color: #ffffff !important;
        font-weight: 800 !important;
    }

    /* GLOWING TITLE ANIMATION */
    @keyframes titleGlow {
        0% {
            text-shadow: 0 0 5px #00c6ff;
        }
        50% {
            text-shadow: 0 0 25px #00c6ff;
        }
        100% {
            text-shadow: 0 0 5px #00c6ff;
        }
    }

    h1 {
        animation: titleGlow 3s infinite;
    }

    /* KPI CARDS */
    div[data-testid="stMetric"] {
        background: linear-gradient(
            135deg,
            #172b48,
            #203c60
        );
        border: 1px solid rgba(0,198,255,0.35);
        padding: 20px;
        border-radius: 18px;
        transition: all 0.35s ease;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
    }

    div[data-testid="stMetric"]:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow: 0 10px 30px rgba(0,198,255,0.3);
    }

    div[data-testid="stMetricValue"] {
        color: #00e5ff !important;
        font-size: 27px !important;
        font-weight: 800 !important;
    }

    div[data-testid="stMetricLabel"] {
        color: #c8d9ed !important;
    }

    /* CHART CONTAINERS */
    div[data-testid="stPlotlyChart"] {
        background: rgba(21,42,68,0.8);
        padding: 12px;
        border-radius: 18px;
        border: 1px solid rgba(0,198,255,0.2);
        transition: all 0.3s ease;
    }

    div[data-testid="stPlotlyChart"]:hover {
        transform: translateY(-4px);
        box-shadow: 0 8px 25px rgba(0,198,255,0.18);
    }

    /* SIDEBAR */
    section[data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #09182b,
            #142c49
        );
    }

    section[data-testid="stSidebar"] * {
        color: #ffffff;
    }

    /* BUTTONS */
    .stButton > button {
        background: linear-gradient(
            90deg,
            #0072ff,
            #00c6ff
        );
        color: white;
        border: none;
        border-radius: 12px;
        padding: 10px 22px;
        font-weight: 700;
        transition: all 0.3s ease;
    }

    .stButton > button:hover {
        transform: scale(1.05);
        box-shadow: 0 5px 20px rgba(0,198,255,0.4);
    }

    /* INPUT BOXES */
    .stTextInput input,
    .stNumberInput input,
    .stDateInput input {
        background-color: #172b48;
        color: white;
        border-radius: 10px;
        border: 1px solid #315477;
    }

    /* SELECT BOXES */
    div[data-baseweb="select"] > div {
        background-color: #172b48;
        border-radius: 10px;
    }

    /* TABS */
    button[data-baseweb="tab"] {
        color: #c8d9ed;
        font-weight: 700;
        transition: all 0.3s ease;
    }

    button[data-baseweb="tab"]:hover {
        color: #00e5ff;
    }

    button[data-baseweb="tab"][aria-selected="true"] {
        color: #00e5ff !important;
        border-bottom-color: #00e5ff !important;
    }

    /* LIVE STATUS INDICATOR */
    .live-indicator {
        display: inline-flex;
        align-items: center;
        gap: 9px;
        padding: 9px 16px;
        background: rgba(0,220,150,0.12);
        border: 1px solid #00dc96;
        border-radius: 25px;
        color: #00dc96;
        font-weight: bold;
        margin-bottom: 20px;
    }

    .live-dot {
        height: 10px;
        width: 10px;
        background: #00dc96;
        border-radius: 50%;
        animation: pulse 1.3s infinite;
    }

    @keyframes pulse {
        0% {
            box-shadow: 0 0 0 0 rgba(0,220,150,0.7);
        }
        70% {
            box-shadow: 0 0 0 10px rgba(0,220,150,0);
        }
        100% {
            box-shadow: 0 0 0 0 rgba(0,220,150,0);
        }
    }

    /* DIVIDERS */
    hr {
        border-color: rgba(0,198,255,0.25);
    }

    /* DATAFRAME AND TABLE */
    div[data-testid="stTable"],
    div[data-testid="stDataFrame"] {
        border-radius: 12px;
        overflow: hidden;
    }

    /* EXPANDERS */
    details {
        background: rgba(21,42,68,0.75);
        border: 1px solid rgba(0,198,255,0.2);
        border-radius: 12px;
        padding: 8px;
    }

    /* SMOOTH PAGE APPEARANCE */
    * {
        scroll-behavior: smooth;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="live-indicator">
        <span class="live-dot"></span>
        DASHBOARD ACTIVE | INTERACTIVE ANALYTICS
    </div>
    """, unsafe_allow_html=True)
