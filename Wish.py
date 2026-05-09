import streamlit as st
import time

# --- PAGE CONFIG ---
st.set_page_config(page_title="Welcome Home ❤️", page_icon="🏠", layout="centered")

# --- SESSION STATE ---
if 'curtains_open' not in st.session_state:
    st.session_state.curtains_open = False

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    .main { background: linear-gradient(to bottom, #fff5f8, #ffffff); }
    .poem-box {
        background: white; 
        padding: 35px; 
        border-radius: 20px; 
        border: 3px double #ff416c; 
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    .welcome-title {
        font-family: 'Georgia', serif;
        color: #8d021f;
        text-align: center;
        font-size: 40px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 1. WELCOME SECTION ---
st.markdown('<h1 class="welcome-title">🏠 Welcome to My Home</h1>', unsafe_allow_html=True)
st.write("<h3 style='text-align: center;'>A Special Surprise for the Best Women in the World! 🌹</h3>", unsafe_allow_html=True)

# Mother holding baby graphic
st.image("Maaaa.png", use_container_width=True, caption="A Mother's Love is the Purest Love ❤️")

st.divider()

# --- 2. THE REVEAL LOGIC ---
if not st.session_state.curtains_open:
    if st.button("✨ Open the Curtains"):
        st.session_state.curtains_open = True
        st.balloons()
        st.rerun()

if st.session_state.curtains_open:
    st.write("### 🎬 Our Beautiful Memories")
    
    # PLAYING YOUR VIDEO
    try:
        with open('Maa.mp4', 'rb') as v_file:
            st.video(v_file.read())
    except FileNotFoundError:
        st.error("Please ensure the video file is named 'Maa.mp4' and is in the same folder!")

    st.divider()

    # --- 3. THE FINAL POEM ---
    if st.button("😊 Smile, Please!"):
        st.snow()
        st.markdown("""
        <div class="poem-box">
            <p style="font-size: 20px; color: #333; line-height: 1.8; font-family: 'Arial', sans-serif;">
                माँ वो छाँव है जो धूप में ठंडक देती है,<br>
                माँ वो दुआ है जो हर दर्द में राहत देती है।<br><br>
                उसकी ममता समंदर से भी गहरी होती है,<br>
                उसकी मुस्कान घर की सबसे बड़ी दौलत होती है।<br><br>
                जब दुनिया थका देती है,<br>
                माँ की गोद सुकून दे जाती है।<br><br>
                जब कोई साथ नहीं होता,<br>
                माँ हर हाल में साथ निभाती है।<br><br>
                मेरी हर जीत में उसका सपना होता है,<br>
                मेरी हर खुशी में उसका अपना होता है।<br><br>
                <b>रब से बस यही फरियाद है मेरी—<br>
                हर जन्म में मिले मुझे माँ तेरी। ❤️</b>
            </p>
            <hr style="border: 1px solid #eee;">
            <p style="color: #ff416c; font-weight: bold; font-size: 18px;">
                Happy Mother's Day to all the amazing mothers in the world!
            </p>
        </div>
        """, unsafe_allow_html=True)

# --- FOOTER ---
st.caption("Created with Love by Prerna 💖")