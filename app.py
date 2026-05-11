import streamlit as st
import random

st.set_page_config(
    page_title="For Adi 💜",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Inject custom HTML/CSS to kill all margins and force full width
st.markdown("""
    <meta name="viewport" content="width=device-width, initial-scale=1, maximum-scale=1, user-scalable=yes">
    <style>
        /* COMPLETELY REMOVE all streamlit outer padding/margins */
        .main > div {
            padding: 0 !important;
            margin: 0 !important;
        }
        .block-container {
            padding-top: 0 !important;
            padding-left: 0 !important;
            padding-right: 0 !important;
            padding-bottom: 0 !important;
            max-width: 100% !important;
            margin: 0 !important;
        }
        section[data-testid="stSidebar"] {
            display: none !important;
        }
        .stApp {
            background: linear-gradient(145deg, #fae8ff 0%, #ffe9e6 100%);
            min-height: 100vh;
            margin: 0;
            padding: 0;
        }
        /* Force inner content to respect a nice max-width but leave background full */
        .custom-container {
            max-width: 600px;
            margin: 0 auto;
            padding: 1rem;
            background: transparent;
        }
        .stButton > button {
            background-color: #f4a3b5;
            color: white;
            border-radius: 40px;
            padding: 0.5rem 1.2rem;
            font-weight: 600;
            border: none;
            width: 100%;
        }
        .stButton > button:hover {
            background-color: #e18b9f;
        }
        textarea {
            background-color: #fffef7;
            border-radius: 25px;
            border: 1px solid #ffe0e0;
            font-size: 16px;
        }
        .message-card {
            background-color: #ffffffdd;
            padding: 1.5rem;
            border-radius: 35px;
            margin: 1rem 0;
            box-shadow: 0 4px 12px rgba(0,0,0,0.03);
        }
        .gentle-text {
            font-size: 1.1rem;
            line-height: 1.5;
            color: #5a3e4b;
        }
        hr {
            margin: 1rem 0;
            border-color: #fbd1d1;
        }
        footer {
            visibility: hidden;
        }
        /* Remove top blank space */
        .stMarkdown {
            margin-top: -1rem;
        }
    </style>
""", unsafe_allow_html=True)

# Wrap all content in a centered container (background remains full)
with st.container():
    st.markdown('<div class="custom-container">', unsafe_allow_html=True)

    # Title and personal dedication
    st.image("https://img.icons8.com/fluency/96/hearts.png", width=70)
    st.markdown("<h1 style='text-align: center; color: #b35770;'>🌸 for Adi 🌸</h1>", unsafe_allow_html=True)

    st.markdown("""
    <div class="message-card">
        <p class="gentle-text" style="text-align: center;">
        <strong>Dear Adi,</strong><br><br>
        I built this little space just for you – to remind you that you are strong, loved, and never alone.<br>
        Whenever life feels heavy, come here. Breathe. Read. Smile.<br>
        You are a wonderful woman, a brilliant former Assistant Girls’ Prefect, and a true friend.<br>
        <strong>– Hafiz</strong> 💙
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ---------- MOTIVATIONAL QUOTE ----------
    st.markdown("### 🌟 Today’s Motivation")
    moti_quotes = [
        "✨ “Believe you can and you’re halfway there.” – Theodore Roosevelt",
        "🌱 “Your present circumstances don’t determine where you go; they merely determine where you start.” – Nido Qubein",
        "💪 “Strength does not come from winning. Your struggles develop your strengths.” – Arnold Schwarzenegger",
        "🌸 “You are allowed to be both a masterpiece and a work in progress simultaneously.” – Sophia Bush",
        "🕊️ “What lies behind us and what lies before us are tiny matters compared to what lies within us.” – Ralph Waldo Emerson"
    ]
    st.info(f"💬 *{random.choice(moti_quotes)}*")

    # ---------- 10 FAILURE STORIES ----------
    with st.expander("📖 10 famous people who failed before they succeeded"):
        failure_stories = [
            "**1. Albert Einstein** – Didn’t speak until age 4, expelled from school. Later won Nobel Prize.",
            "**2. Oprah Winfrey** – Fired from her first TV job. Became media mogul.",
            "**3. J.K. Rowling** – Rejected by 12 publishers. Harry Potter became a global phenomenon.",
            "**4. Walt Disney** – Fired for “lacking imagination”. Created Disneyland.",
            "**5. Stephen King** – First novel rejected 30 times. Became best‑selling author.",
            "**6. Michael Jordan** – Cut from high school basketball team. Won 6 NBA championships.",
            "**7. Thomas Edison** – Teachers said he was “too stupid to learn”. Held over 1000 patents.",
            "**8. Beyoncé** – Lost a talent competition as a child. Became a global icon.",
            "**9. Steve Jobs** – Fired from Apple. Later returned and changed the world.",
            "**10. Vera Wang** – Failed to make Olympic team, failed as editor. Became famous fashion designer."
        ]
        for story in failure_stories:
            st.markdown(f"- {story}")

    # ---------- BIBLE VERSES ----------
    with st.expander("📖 Bible Verses for Strength & Hope"):
        bible_verses = [
            "💪 **Isaiah 41:10** – “So do not fear, for I am with you; do not be dismayed, for I am your God. I will strengthen you and help you.”",
            "🌸 **Jeremiah 29:11** – “For I know the plans I have for you, declares the Lord, plans to give you hope and a future.”",
            "🕊️ **Philippians 4:13** – “I can do all things through Christ who strengthens me.”",
            "🌿 **Psalm 46:1** – “God is our refuge and strength, an ever‑present help in trouble.”",
            "🙏 **Romans 8:28** – “And we know that in all things God works for the good of those who love him.”",
            "💖 **Joshua 1:9** – “Be strong and courageous. Do not be afraid, for the Lord your God will be with you wherever you go.”"
        ]
        for verse in bible_verses:
            st.markdown(f"- {verse}")

    # ---------- BREATHING EXERCISE ----------
    with st.expander("🌬️ Need to breathe? (4‑7‑8 breathing)"):
        st.markdown("""
        **1.** Inhale quietly through your nose for **4 seconds**  
        **2.** Hold your breath for **7 seconds**  
        **3.** Exhale completely through your mouth for **8 seconds**  
        Repeat 3–4 times – this calms your nervous system.
        """)

    # ---------- COMFORT BUTTON ----------
    comfort_messages = [
        "Hey Adi 💙 It’s Hafiz. You’re not alone. That heavy feeling? It will pass. You’ve survived every hard day so far. I’m proud of you.",
        "Close your eyes for 10 seconds. You’re still here. You’re still fighting. That’s courage. You are so cherished, Adi.",
        "Remember when we were prefects? You handled pressures with so much grace. That same grace is still inside you. Breathe. You’ve got this.",
        "It’s okay to break down. That just means you’ve been strong for too long. Let it out. I’m here, and God is here.",
        "You are God‑fearing and hardworking – that combination is unstoppable. Today might feel heavy, but tomorrow is a new page. I believe in you.",
        "Let me remind you: you were Assistant Girls' Prefect for a reason. You are a leader, a light, and a beautiful soul. Don’t let hard days make you forget that."
    ]
    if st.button("💔 I’m feeling low right now"):
        chosen = random.choice(comfort_messages)
        st.markdown(f"<div class='message-card' style='background:#fce4ec;'><p class='gentle-text'>{chosen}</p></div>", unsafe_allow_html=True)
        st.balloons()

    # ---------- GRATITUDE BOX ----------
    st.markdown("### 🌼 one good thing")
    st.markdown("*Write one small good thing about today – real or imaginary.*")
    gratitude = st.text_area("", placeholder="e.g., I saw a beautiful flower, or I finished one task, or I’m proud of myself for waking up.", height=80)
    if gratitude:
        if st.button("🌷 save that good thing"):
            st.success("That good thing exists. And so does your strength. Keep going, Adi. 💜")
            st.balloons()

    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; font-size: 0.9rem; color: #a36c7f;'>
        You were an amazing Assistant Girls’ Prefect.<br>
        You are still that amazing, God‑fearing, hardworking woman.<br>
        <strong>I cherish you, Adi. – Hafiz</strong>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("<p style='text-align: center;'>💜</p>", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)