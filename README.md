# 💼 Interactive Python Streamlit Portfolio

A premium, modern, and highly responsive developer portfolio built entirely in Python using **Streamlit**. 

## ✨ Features
- **Sleek Custom Theme**: Dark mode styled using custom theme parameters and modern CSS micro-animations.
- **Responsive Layout**: Designed with containers, cards, and dynamic grid structures.
- **Interactive Navigation**: Clean sidebar options mapping to independent sections (About Me, Skills, Timeline, Projects, Contact).
- **Skill Visualizer**: Displays tech proficiencies utilizing progress bars.
- **Projects Grid**: Columns hosting modern card interfaces, tech stacks, and active links.
- **Functional Contact Form**: Real-time form evaluation and submission toast confirmation.
- **Fully Customizable**: All text and metadata reside in a clean dictionary block at the top of `app.py`.

---

## 🚀 Getting Started

### 1. Install Dependencies
Ensure you have Python 3.8+ installed, then run:
```bash
pip install -r requirements.txt
```

### 2. Run the Application
Start the Streamlit development server locally:
```bash
streamlit run app.py
```

Streamlit will automatically launch the portfolio website in your default web browser (typically at `http://localhost:8501`).

---

## 🛠️ Personalizing Your Portfolio

Open `app.py` in your favorite code editor. Near the top of the file, you will find the `PORTFOLIO DATA CONFIGURATION` section:

- **`PROFILE_INFO`**: Modify your name, tagline, email, location, and social handles.
- **`SKILLS`**: Group technical competencies into categories, designating a proficiency percentage from `0` to `100`.
- **`PROJECTS`**: Add or remove objects to the project array. Specify title, description, custom technology tags, and links.
- **`EXPERIENCE`**: List your historical professional timeline, companies, durations, and key bullet achievements.
