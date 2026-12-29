# IronCore Gym — Gym Management System

A basic **Gym Management System** website built with **Flask**, **HTML** and **CSS** for the
**AICT (SE-112L)** lab task.

The project uses Flask to manage routes for three pages, serves dynamic content with
Jinja2 templates (HTML files in the `templates/` folder), and styles the website with
CSS (in the `static/` folder).

---

## Pages

| Page | Route | Description |
|------|-------|-------------|
| **Home** | `/` | Welcome message and gym highlights (equipment, trainers, 24/7 access, nutrition). |
| **About Us** | `/about` | The gym's mission, team members and facilities. |
| **Membership** | `/membership` | Membership plans (Basic, Standard, Premium) and included services. |

---

## Project Structure

```
gym-management-system/
├── app.py                  # Flask application and routes
├── requirements.txt        # Python dependencies
├── .gitignore              # Files ignored by Git
├── README.md               # Project documentation (this file)
├── templates/              # HTML templates (Jinja2)
│   ├── base.html           # Shared layout (header, nav, footer)
│   ├── index.html          # Home page
│   ├── about.html          # About Us page
│   └── membership.html     # Membership page
└── static/                 # Static assets
    └── css/
        └── style.css       # Global stylesheet
```

---

## Purpose

The purpose of this project is to demonstrate:

- Creating a Flask application and defining routes with `@app.route`.
- Rendering HTML templates with `render_template()` and Jinja2 template inheritance.
- Serving static files (CSS) through Flask's `static` folder.
- Organising a Flask project with a clean, standard directory structure.
- Version-controlling the project with Git and publishing it to GitHub.

---

## Prerequisites

- Python 3.8 or newer
- pip (Python package manager)
- Git (optional, for cloning)

---

## Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/hamdannaeem456-hash/gym-management-system.git
cd gym-management-system
```

### 2. (Recommended) Create a virtual environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
python app.py
```

### 5. Open in your browser

Visit **http://127.0.0.1:5000**

- Home: <http://127.0.0.1:5000/>
- About Us: <http://127.0.0.1:5000/about>
- Membership: <http://127.0.0.1:5000/membership>

Press `Ctrl + C` in the terminal to stop the server.

---

## Technologies Used

- **Python 3** — programming language
- **Flask 3** — web framework
- **Jinja2** — templating engine (bundled with Flask)
- **HTML5** — page structure
- **CSS3** — styling and responsive layout

---

## Author

**Hamdan Naeem** — AICT (SE-112L), SSUET
