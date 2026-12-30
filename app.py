from datetime import datetime
from zoneinfo import ZoneInfo
import streamlit as st
import streamlit.components.v1 as components


st.set_page_config(page_title="Happy New Year", page_icon="🎀", layout="centered")


if "note_open" not in st.session_state:
    st.session_state.note_open = False
if "no_count" not in st.session_state:
    st.session_state.no_count = 0
if "said_yes" not in st.session_state:
    st.session_state.said_yes = False


st.markdown(
    """
    <style>
    /* Soft blush pink gradient background */
    .stApp {
        background: linear-gradient(160deg, #fff0f5 0%, #fde2eb 50%, #f9d5e2 100%);
        color: #5a3843;
    }

    /* Clean, centered typography */
    h1, h2, h3 {
        color: #b54d6e !important;
        font-family: 'Georgia', serif !important;
        text-align: center;
    }

    /* Countdown metric cards */
    div[data-testid="stMetric"] {
        background-color: rgba(255, 255, 255, 0.85);
        border: 1px solid #f5c2d3;
        border-radius: 18px;
        padding: 16px 12px;
        text-align: center;
        box-shadow: 0 6px 20px rgba(181, 77, 110, 0.08);
    }
    div[data-testid="stMetricLabel"],
    div[data-testid="stMetricLabel"] * {
        color: #9e3d5e !important;
        font-weight: 600 !important;
        justify-content: center;
    }
    div[data-testid="stMetricValue"],
    div[data-testid="stMetricValue"] * {
        color: #b54d6e !important;
        font-weight: 700 !important;
    }

    /* Soft pill button */
    div.stButton {
        display: flex;
        justify-content: center;
        margin-top: 10px;
    }
    div.stButton > button {
        background-color: #e88ca8;
        color: #ffffff;
        border: none;
        border-radius: 999px;
        padding: 12px 32px;
        font-size: 1rem;
        font-family: 'Georgia', serif;
        box-shadow: 0 4px 14px rgba(232, 140, 168, 0.35);
        transition: all 0.2s ease;
    }
    div.stButton > button:hover {
        background-color: #d97393;
        color: #ffffff;
        transform: translateY(-2px);
    }

    /* Divider & status boxes */
    hr {
        border-color: #f2b8cb !important;
    }
    div[data-testid="stAlert"] {
        background-color: rgba(255, 255, 255, 0.75);
        border: 1px solid #f5c2d3;
        border-radius: 16px;
        color: #6b3d4c;
        text-align: center;
    }

    /* Cute white glass card for the note */
    .note-card {
        background-color: rgba(255, 255, 255, 0.82);
        border: 1px solid #f5c2d3;
        border-radius: 22px;
        padding: 28px 30px;
        margin-top: 18px;
        font-family: 'Georgia', serif;
        font-style: italic;
        font-size: 1.15rem;
        line-height: 1.8;
        color: #5a3843;
        text-align: center;
        box-shadow: 0 10px 30px rgba(181, 77, 110, 0.1);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Customize Here ---
HER_NAME = "Sthandwa Sam"
NEW_YEAR_MESSAGE = """
I would love to thank you for being in my life, 2026 was a very hard year but having you around made the year feel eaisier than it was.<br><br>
You have taught me so much , I see my myself becoming a better version because of you .<br><br>
It's been only 2 years but it feels its been more than that . I Can't wait to see what 2027 has in store for us .<br><br>
<strong>HAPPY NEW YEAR STHANDWA SAM!! FROM YOUR POOKIE</strong> 🎀
"""


now = datetime.now(ZoneInfo("Africa/Johannesburg"))

target = datetime(2027, 1, 1, 0, 0, 0, tzinfo=ZoneInfo("Africa/Johannesburg"))
remaining = target - now

if remaining.total_seconds() > 0:

    hours, rem = divmod(int(remaining.total_seconds()), 3600)
    minutes, seconds = divmod(rem, 60)

    st.title("Countdown to 2027 🎀")
    col1, col2, col3 = st.columns(3)
    col1.metric("Hours", f"{hours:02d}")
    col2.metric("Minutes", f"{minutes:02d}")
    col3.metric("Seconds", f"{seconds:02d}")

    st.write("---")
    st.info("Surprise waiting on the other side, but you have to be patient. Pookie lookie 💗")
else:

    st.title(f"Happy New Year, {HER_NAME} 🎀")
    st.write("---")
    st.success("It's 2027! ✨")

    if st.button("Open your New Year's note 💌"):
        st.session_state.note_open = True
        st.balloons()

    if st.session_state.note_open:
        st.markdown(
            f'<div class="note-card">{NEW_YEAR_MESSAGE}</div>',
            unsafe_allow_html=True,
        )


        st.write("---")
        st.subheader("Do you love me tooo? 🥺")


        yes_scale = 2 ** st.session_state.no_count
        yes_font = 1.1 * yes_scale
        yes_pad_y = 14 * yes_scale
        yes_pad_x = 32 * yes_scale

        no_scale = max(0.72 ** st.session_state.no_count, 0.15)
        no_font = 1.0 * no_scale
        no_pad_y = 12 * no_scale
        no_pad_x = 32 * no_scale
        no_opacity = max(1.0 - (st.session_state.no_count * 0.2), 0.15)

        st.markdown(
            f"""
            <style>
            .st-key-yes_btn button,
            .st-key-yes_btn_only button {{
                background-color: #ff6f9c !important;
                color: #ffffff !important;
                font-size: {yes_font}rem !important;
                padding: {yes_pad_y}px {yes_pad_x}px !important;
                border-radius: 50% / 40% !important;
                box-shadow: 0 8px 25px rgba(255, 111, 156, 0.45) !important;
                min-height: fit-content !important;
                height: auto !important;
                line-height: 1.2 !important;
                transition: all 0.25s ease !important;
            }}
            .st-key-no_btn button {{
                background-color: #ffffff !important;
                color: #b54d6e !important;
                border: 1px solid #f5c2d3 !important;
                font-size: {no_font}rem !important;
                padding: {no_pad_y}px {no_pad_x}px !important;
                opacity: {no_opacity} !important;
                min-height: fit-content !important;
                height: auto !important;
                line-height: 1.2 !important;
                transition: all 0.25s ease !important;
            }}
            </style>
            """,
            unsafe_allow_html=True,
        )

        if not st.session_state.said_yes:
            if st.session_state.no_count < 5:
                col_yes, col_no = st.columns([2, 1])
                with col_yes:
                    if st.button("💖 YES", key="yes_btn"):
                        st.session_state.said_yes = True
                        st.balloons()
                        st.rerun()
                with col_no:
                    if st.button("💔 No", key="no_btn"):
                        st.session_state.no_count += 1
                        st.rerun()
            else:
          
                if st.button("💖 YES", key="yes_btn_only"):
                    st.session_state.said_yes = True
                    st.balloons()
                    st.rerun()
        else:
            st.markdown(
                """
                <div class="note-card" style="font-style: normal; font-size: 1.35rem; color: #b54d6e;">
                    pookie still love's me in 2027 yay!!! 😊🥰💖💗💕
                </div>
                """,
                unsafe_allow_html=True,
            )
   
            components.html(
                """
                <style>
                body { margin: 0; overflow: hidden; background: transparent; }
                .item {
                    position: fixed;
                    bottom: -50px;
                    font-size: 2.2rem;
                    animation: rise linear infinite;
                    user-select: none;
                }
                @keyframes rise {
                    0%   { transform: translateY(0) scale(0.5) rotate(0deg); opacity: 0; }
                    15%  { opacity: 1; }
                    85%  { opacity: 1; }
                    100% { transform: translateY(-420px) scale(1.2) rotate(25deg); opacity: 0; }
                }
                </style>
                <div class="item" style="left: 5%;  animation-duration: 4.5s; animation-delay: 0s;">🦋</div>
                <div class="item" style="left: 15%; animation-duration: 5.2s; animation-delay: 0.4s;">🌸</div>
                <div class="item" style="left: 25%; animation-duration: 4.0s; animation-delay: 0.9s;">🌺</div>
                <div class="item" style="left: 35%; animation-duration: 5.5s; animation-delay: 0.2s;">🦋</div>
                <div class="item" style="left: 45%; animation-duration: 4.3s; animation-delay: 0.7s;">🌷</div>
                <div class="item" style="left: 55%; animation-duration: 5.0s; animation-delay: 0.1s;">🌼</div>
                <div class="item" style="left: 65%; animation-duration: 4.6s; animation-delay: 1.1s;">🦋</div>
                <div class="item" style="left: 75%; animation-duration: 5.3s; animation-delay: 0.5s;">🌸</div>
                <div class="item" style="left: 85%; animation-duration: 4.4s; animation-delay: 0.8s;">💐</div>
                <div class="item" style="left: 92%; animation-duration: 5.1s; animation-delay: 0.3s;">🦋</div>
                """,
                height=350,
            )