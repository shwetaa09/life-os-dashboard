"""
Life-OS :: Wellbeing Dashboard
A brutal-but-fair AI life coach that reads your screen time data and hands you
a mirror -- literally, in the form of a generated avatar.
"""

import os
import pandas as pd
import streamlit as st
from datetime import datetime
from dotenv import load_dotenv
from google import genai
import urllib.parse

# ──────────────────────────────────────────────────────────────
# CONFIG
# ──────────────────────────────────────────────────────────────
load_dotenv()

st.set_page_config(
    page_title="Life-OS | Wellbeing Dashboard",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded",
)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")


# ──────────────────────────────────────────────────────────────
# PHASE 1: DATA PIPELINE
# ──────────────────────────────────────────────────────────────
@st.cache_data
def load_data(path: str = "screentime.csv") -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Date"] = pd.to_datetime(df["Date"])
    return df


df = load_data()


# ──────────────────────────────────────────────────────────────
# PHASE 3 (part): THE DATA BRIDGE
# Aggregate a day's usage into a clean string Gemini can reason over
# ──────────────────────────────────────────────────────────────
def summarize_day(day_df: pd.DataFrame) -> str:
    """Aggregate minutes per category and per app, return a clean string for the LLM."""
    by_category = (
        day_df.groupby("Category")["Minutes_Used"].sum().sort_values(ascending=False)
    )
    by_app = (
        day_df.groupby("App_Name")["Minutes_Used"].sum().sort_values(ascending=False)
    )
    total = day_df["Minutes_Used"].sum()

    summary = (
        f"Total screen time: {total} minutes ({total / 60:.1f} hours)\n\n"
        f"Breakdown by category (minutes):\n{by_category.to_string()}\n\n"
        f"Breakdown by app (minutes):\n{by_app.to_string()}"
    )
    return summary


def get_ai_coaching(summary_text: str, goal_minutes: int) -> str:
    """Send the aggregated data to Gemini and get back a personalized coaching response."""
    if not GEMINI_API_KEY:
        return None

    prompt = f"""
You are "Coach Life-OS" -- a holistic life coach who is brutally honest but fundamentally
on the user's side. You have access to their screen time data for today.

DATA:
{summary_text}

Their daily screen time goal is {goal_minutes} minutes.

Your task:
1. Give a punchy one-line verdict on today (be direct, not mean -- think "tough love", not "insult").
2. Call out the SPECIFIC category or app that ate the most time, by name.
3. This is the most important part: do NOT just say "use your phone less." Instead, suggest
   concrete, real-world REPLACEMENTS for the wasted time. If they burned hours on Social Media
   or Entertainment, propose specific alternatives (a 20-minute walk, meal-prepping, calling a
   friend instead of scrolling, reading 10 pages, a quick workout, journaling, etc.) sized to
   roughly match the time they lost.
4. If their Education or Coding time was strong, acknowledge it -- don't be a hater for no reason.
5. End with ONE small, achievable action they can take in the next hour.

Keep the whole response under 180 words. Use markdown with short paragraphs or bullet points.
Do not use generic filler like "remember, balance is key."
"""

    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
    )
    return response.text


def get_avatar_prompt(summary_text: str, goal_minutes: int, total_minutes: int) -> str:
    """Ask Gemini to generate a short visual description for the Guilt-Trip Avatar,
    based on how the day actually went."""
    if not GEMINI_API_KEY:
        # Fallback so the avatar still works without an API key
        if total_minutes > goal_minutes * 1.3:
            return "a sluggish zombie slumped on a couch, glued to a glowing phone in a dark room, digital art"
        elif total_minutes > goal_minutes:
            return "a tired office worker scrolling a phone at a cluttered desk, slightly overwhelmed, digital art"
        else:
            return "a focused warrior standing confidently in sunrise light, calm and disciplined, digital art"

    prompt = f"""
Based on this screen time data, write ONE short image-generation prompt (max 20 words)
describing a character/avatar that visually represents how the day went.

DATA:
{summary_text}

Daily goal: {goal_minutes} minutes. Actual: {total_minutes} minutes.

Rules:
- If usage was well over goal, describe something like "a lazy zombie staring at a glowing rectangle."
- If usage was under or near goal, describe something like "a focused warrior" or "a calm, disciplined character."
- Output ONLY the raw image prompt text. No quotes, no explanation, no markdown.
"""
    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt,
    )
    return response.text.strip()


def build_avatar_image_url(visual_prompt: str) -> str:
    """Pollinations.ai turns any text prompt into an image via a simple GET URL -- no API key needed."""
    encoded = urllib.parse.quote(visual_prompt)
    return f"https://image.pollinations.ai/prompt/{encoded}?width=512&height=512&nologo=true"


# ──────────────────────────────────────────────────────────────
# PHASE 2: SIDEBAR CONTROLS
# ──────────────────────────────────────────────────────────────
st.sidebar.title("🧠 Life-OS Controls")
st.sidebar.caption("Configure your daily view")

available_dates = sorted(df["Date"].dt.date.unique(), reverse=True)
selected_date = st.sidebar.selectbox(
    "📅 Select a day",
    available_dates,
    format_func=lambda d: d.strftime("%A, %d %b %Y"),
)

daily_goal_minutes = st.sidebar.slider(
    "🎯 Daily Screen Time Goal (minutes)",
    min_value=60,
    max_value=600,
    value=240,
    step=15,
    help="Set your target max screen time per day.",
)

st.sidebar.markdown("---")
run_coach = st.sidebar.button("🚀 Get AI Coaching", use_container_width=True, type="primary")

if not GEMINI_API_KEY:
    st.sidebar.warning(
        "No GEMINI_API_KEY found. Add one to your .env file (or Streamlit Secrets) "
        "to unlock live AI coaching and avatar prompts. A fallback demo mode is active."
    )


# ──────────────────────────────────────────────────────────────
# MAIN PAGE HEADER
# ──────────────────────────────────────────────────────────────
st.title("🧠 Life-OS — Wellbeing Dashboard")
st.caption("Your screen time, visualized. Your habits, held accountable.")

day_df = df[df["Date"].dt.date == selected_date]
total_today = int(day_df["Minutes_Used"].sum())
top_app_row = day_df.groupby("App_Name")["Minutes_Used"].sum().sort_values(ascending=False)
top_app = top_app_row.index[0] if not top_app_row.empty else "N/A"
top_app_minutes = int(top_app_row.iloc[0]) if not top_app_row.empty else 0
delta_minutes = total_today - daily_goal_minutes


# ──────────────────────────────────────────────────────────────
# PHASE 2: KPI ROW
# ──────────────────────────────────────────────────────────────
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        label="⏱️ Total Screen Time Today",
        value=f"{total_today} min",
        delta=f"{total_today / 60:.1f} hrs",
    )

with col2:
    st.metric(
        label="📱 Most Used App",
        value=top_app,
        delta=f"{top_app_minutes} min",
    )

with col3:
    st.metric(
        label="🎯 Vs. Daily Goal",
        value=f"{daily_goal_minutes} min goal",
        delta=f"{delta_minutes:+d} min",
        delta_color="inverse",  # positive delta (over goal) shown as bad
    )

st.markdown("---")


# ──────────────────────────────────────────────────────────────
# PHASE 2: VISUALIZATIONS (14-day trend)
# ──────────────────────────────────────────────────────────────
st.subheader("📊 14-Day Screen Time Trend")

tab1, tab2 = st.tabs(["By Total Minutes", "By Category"])

with tab1:
    daily_totals = df.groupby(df["Date"].dt.date)["Minutes_Used"].sum()
    st.bar_chart(daily_totals)

with tab2:
    cat_trend = df.pivot_table(
        index=df["Date"].dt.date, columns="Category", values="Minutes_Used", aggfunc="sum"
    ).fillna(0)
    st.line_chart(cat_trend)

st.markdown("---")

st.subheader(f"🔍 Breakdown for {selected_date.strftime('%A, %d %b %Y')}")
c1, c2 = st.columns(2)
with c1:
    st.markdown("*By Category*")
    st.bar_chart(day_df.groupby("Category")["Minutes_Used"].sum())
with c2:
    st.markdown("*By App*")
    st.bar_chart(day_df.groupby("App_Name")["Minutes_Used"].sum())

st.markdown("---")


# ──────────────────────────────────────────────────────────────
# PHASE 3: AI COACHING + PHASE 4: GUILT-TRIP AVATAR
# ──────────────────────────────────────────────────────────────
st.subheader("🤖 Coach Life-OS Says...")

if run_coach:
    summary_text = summarize_day(day_df)

    coach_col, avatar_col = st.columns([2, 1])

    with coach_col:
        with st.spinner("Coach is reading your data..."):
            advice = get_ai_coaching(summary_text, daily_goal_minutes)

        if advice is None:
            st.warning(
                "⚠️ No Gemini API key configured, so here's your raw data summary instead "
                "of a live coaching response:"
            )
            st.code(summary_text, language="text")
        else:
            severity = "high" if total_today > daily_goal_minutes * 1.3 else (
                "medium" if total_today > daily_goal_minutes else "low"
            )
            if severity in ("high", "medium"):
                st.warning(advice)
            else:
                st.info(advice)

        with st.expander("📄 Raw data sent to the AI"):
            st.code(summary_text, language="text")

    with avatar_col:
        st.markdown("*🪞 Your Guilt-Trip Avatar*")
        with st.spinner("Generating your avatar..."):
            visual_prompt = get_avatar_prompt(summary_text, daily_goal_minutes, total_today)
            image_url = build_avatar_image_url(visual_prompt)
        st.image(image_url, use_container_width=True, caption=visual_prompt)
else:
    st.info("👈 Click *Get AI Coaching* in the sidebar to get your personalized breakdown and avatar.")


st.markdown("---")
st.caption(
    f"Life-OS Dashboard · Data last refreshed {datetime.now().strftime('%d %b %Y, %H:%M')} · "
    "Built with Streamlit + Gemini"
)