# 🧠 Life-OS — Wellbeing Dashboard


$ whoami
> Shweta Chaubey — AI Builder Track, MirAI School of Technology, Summer Internship 2026

$ cat mission.txt
> visualize screen time. get roasted by AI. touch grass.


---

## > overview

Digital addiction is easy to joke about and hard to actually fix. *Life-OS* is my
attempt at a dashboard that doesn't just show you a chart and call it a day — it hands
your screen time data to *Gemini* and asks it to act like a coach who's actually paying
attention. It calls out exactly which app ate your time, and instead of the generic
"use your phone less," it suggests specific real-world things to do instead. It also
generates a *Guilt-Trip Avatar* — a small AI-generated image that visually represents
how the day actually went.

---

## > tech_stack

bash
streamlit       # dashboard UI
pandas          # data wrangling
google-genai    # Gemini API SDK
python-dotenv   # env var management


---

## > features


[x] Sidebar filters — pick any day, set your daily screen-time goal
[x] KPI row — total usage, top app, delta vs. goal (inverse-colored)
[x] 14-day trend charts — bar + line, by total and by category
[x] Daily category/app breakdown charts
[x] AI Data Bridge — aggregates raw CSV into a clean summary string
[x] Gemini-powered coaching — specific, actionable, not generic
[x] Guilt-Trip Avatar — Gemini writes a visual prompt based on the day's
    data, rendered as a live-generated image (via Pollinations.ai)


---

## > run_locally

bash
# 1. clone the repo
git clone https://github.com/shwetaa09/life-os-dashboard.git
cd life-os-dashboard

# 2. install dependencies
pip install -r requirements.txt

# 3. set up your API key
cp .env.example .env
# then edit .env and paste your Gemini key
# get one free at https://aistudio.google.com/app/apikey

# 4. launch
streamlit run app.py


---

## > project_structure


life-os-dashboard/
├── app.py              # main Streamlit application
├── screentime.csv       # 14-day screen time dataset
├── requirements.txt     # python dependencies
├── .env.example          # template for your Gemini API key
├── .gitignore
└── README.md


---

## > data_schema (screentime.csv)

| Column        | Type   | Example         |
|---------------|--------|-----------------|
| Date          | date   | 2026-08-05      |
| App_Name      | string | Instagram       |
| Category      | string | Social Media    |
| Minutes_Used  | int    | 67              |

---

## > deployment

Deployed on *Streamlit Community Cloud*. To deploy your own:


1. push this repo to GitHub (make sure .env is gitignored!)
2. go to share.streamlit.io -> New app
3. point it at app.py
4. add GEMINI_API_KEY under App Settings -> Secrets:
   GEMINI_API_KEY = "your_key_here"
5. deploy


🔗 *Live Demo:* [Try it here](https://life-os-dashboard-vc8rt8dauyxenidsgl8oou.streamlit.app)
---

## > learnings

Building this taught me more about prompt engineering than I expected. Getting Gemini
to give specific advice — naming the actual app and minutes instead of saying "cut
back on screen time" — took a few rounds of rewriting the system prompt with stricter
instructions. Midway through the project, Google also deprecated the gemini-2.0-flash
model I'd started with, which was a good reminder to keep an eye on API changelogs
even for a capstone project. The Guilt-Trip Avatar was the most fun part to build —
watching Gemini describe your day as either "a focused warrior" or "a zombie glued
to a phone" never got old.

---

## > status


[ONLINE] dashboard: live
[ONLINE] ai coach: roasting responsibly
[TODO]   you: go outside
