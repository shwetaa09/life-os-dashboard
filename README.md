# 🧠 Life-OS — Wellbeing Dashboard


$ whoami
> a developer who got tired of doomscrolling and built a dashboard to call it out

$ cat mission.txt
> visualize screen time. get roasted by AI. touch grass.


---

## > overview

*Life-OS* is a Streamlit dashboard that ingests daily screen time data and hands it
to *Gemini* to act as a brutal-but-fair personal life coach. It doesn't just tell you
to "use your phone less" — it looks at exactly where your time went and suggests
real-world replacements for it. It also generates a *Guilt-Trip Avatar* that visually
represents how your day actually went.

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
git clone <your-repo-url>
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
├── screentime.csv       # 14-day synthetic screen time dataset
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


---

## > status


[ONLINE] dashboard: live
[ONLINE] ai coach: roasting responsibly
[TODO]   you: go outside