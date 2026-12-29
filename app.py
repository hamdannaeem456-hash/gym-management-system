"""
Gym Management System
AICT (SE-112L) - Lab Task

A simple Flask web application with three pages:
  - Home        (/)
  - About Us    (/about)
  - Membership  (/membership)

Run locally:
    pip install -r requirements.txt
    python app.py
Then open http://127.0.0.1:5000 in your browser.
"""

from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def home():
    """Home page: welcome message and gym highlights."""
    highlights = [
        {
            "icon": "🏋️",
            "title": "Modern Equipment",
            "text": "Latest strength and cardio machines maintained daily.",
        },
        {
            "icon": "🧑‍🏫",
            "title": "Certified Trainers",
            "text": "Personal coaching from nationally certified fitness trainers.",
        },
        {
            "icon": "🕒",
            "title": "Open 24/7",
            "text": "Train whenever it suits you — we never close.",
        },
        {
            "icon": "🥗",
            "title": "Nutrition Support",
            "text": "Free diet plans tailored to your fitness goals.",
        },
    ]
    return render_template("index.html", highlights=highlights)


@app.route("/about")
def about():
    """About Us page: mission, team and facilities."""
    team = [
        {"name": "Ahmed Khan", "role": "Head Trainer", "exp": "10 years"},
        {"name": "Sara Ali", "role": "Fitness Coach", "exp": "6 years"},
        {"name": "Bilal Ahmed", "role": "Nutritionist", "exp": "8 years"},
    ]
    facilities = [
        "Free-weights and strength zone",
        "Cardio and treadmill area",
        "Group class studio (yoga, HIIT, spinning)",
        "Sauna and steam room",
        "Locker rooms with showers",
        "Juice bar and lounge",
    ]
    return render_template("about.html", team=team, facilities=facilities)


@app.route("/membership")
def membership():
    """Membership page: plans and services."""
    plans = [
        {
            "name": "Basic",
            "price": "2,500",
            "period": "per month",
            "features": [
                "Gym floor access",
                "Locker room access",
                "1 free fitness assessment",
            ],
            "featured": False,
        },
        {
            "name": "Standard",
            "price": "4,000",
            "period": "per month",
            "features": [
                "Everything in Basic",
                "Group classes included",
                "Personal trainer (2 sessions/month)",
                "Nutrition plan",
            ],
            "featured": True,
        },
        {
            "name": "Premium",
            "price": "6,500",
            "period": "per month",
            "features": [
                "Everything in Standard",
                "Unlimited personal training",
                "Sauna and steam room",
                "Guest passes (2/month)",
            ],
            "featured": False,
        },
    ]
    return render_template("membership.html", plans=plans)


if __name__ == "__main__":
    app.run(debug=True)
