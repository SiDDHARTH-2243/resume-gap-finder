# Resume Gap Finder

**Live Demo:** [Resume Gap Finder](https://resume-gap-finder.onrender.com)
*(Note: Hosted on Render's free tier. The initial load may take up to 50 seconds if the instance is waking up).*

A custom ATS (Applicant Tracking System) parsing engine built to detect exact missing keywords between a resume and a job description. 

Most commercial and open-source parsers rely on flawed substring matching (e.g., falsely matching the skill "ROS" because it found the word "c**ros**s-referencing"). This project solves that hallucination problem using strict Regular Expressions alongside a semantic AI safety net.

## 🧠 Core Engineering Features

* **Strict Regex Boundaries:** Utilizes Negative Lookarounds `(?<!\w)` to isolate exact technical skills, safely parsing special characters (like `C++` or `.NET`) without breaking the regex engine.
* **Semantic AI Rescue:** If an exact keyword match fails, the engine runs a fallback comparison using `spaCy` and `sentence-transformers` to detect skills expressed in different phrasing.
* **Zero-Division Guards:** Custom backend logic to handle non-technical job descriptions, preventing false-positive 100% matches when zero measurable skills are detected.
* **Automated Deployment:** CI/CD pipeline integrated with Render for continuous deployment.

## 🛠 Tech Stack

* **Backend:** Python, Flask
* **NLP / AI:** spaCy, sentence-transformers
* **Frontend:** Vanilla HTML / CSS / JS
* **Hosting:** Render

## 💻 Local Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/SiDDHARTH-2243/resume-gap-finder.git](https://github.com/SiDDHARTH-2243/resume-gap-finder.git)
