# 🚀 AI Discipline & Habit Tracker

A full-stack web application designed to log daily habits, track productivity, and provide automated, data-driven insights into behavioral patterns.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-Backend-black?style=for-the-badge&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite)
![HTML](https://img.shields.io/badge/HTML5-Frontend-E34F26?style=for-the-badge&logo=html5)

## 📌 Project Overview
This application goes beyond basic habit tracking by analyzing the correlation between different lifestyle factors (like diet) and overall productivity. By calculating consistency rates and identifying failure points, the system generates dynamic "AI Insights" to help users optimize their daily routines.

## ✨ Key Features...
* **🧠 Automated AI Insights:** Analyzes the SQLite database to find correlations (e.g., detecting if a "Poor" diet consistently leads to missed study sessions) and generates personalized alerts.
* **📊 Visual Dashboard:** Dynamically renders productivity scores, consistency percentages, and historical graphs using Flask's HTML templating.
* **💾 Relational Database:** Utilizes `tracker.db` (SQLite) for persistent, lightweight data storage of user logs and metrics.
* **🌐 Full-Stack Architecture:** Cleanly separates backend routing (`app.py`), frontend views (`templates/`), and static assets (`static/`).

## 📂 Repository Structure
* `app.py`: The core Flask application handling routing, database queries, and the insight-generation logic.
* `tracker.db`: The SQLite database storing daily records.
* `templates/`: Contains the HTML structure (`dashboard.html`, `index.html`) rendered by Flask.
* `static/`: Stores static assets like `icon.png` and stylesheets.

## 🛠️ How to Run Locally
1. Clone this repository:
   ```bash
   git clone [https://github.com/ayushraj623/ai-discipline-tracker.git](https://github.com/ayushraj623/ai-discipline-tracker.git)
