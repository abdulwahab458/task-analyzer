📌 Task Analyzer — Intelligent Task Prioritization System

A smart task-ranking tool that analyzes tasks based on urgency, importance, effort, and dependencies, then generates a weighted priority score using customizable strategies like Smart, Fast, Impact, and Deadline.

🚀 Features

Add tasks manually or import tasks through JSON
Multiple priority strategies (Smart, Fast, Impact, Deadline)
Dynamic scoring algorithm based on weighted attributes
Dependency-aware priority calculation
Clean UI and detailed explanation for each ranked task
API integration with Django backend

📦 Setup Instructions
1. Clone the repository
git clone https://github.com/abdulwahab458/task-analyzer.git
cd task-analyzer

2. Backend Setup (Django + DRF)
cd backend
python -m venv venv
venv\Scripts\activate       # Windows  
source venv/bin/activate    # Mac/Linux
pip install -r requirements.txt

3. Run Migrations
python manage.py migrate

4. Start Django Server
python manage.py runserver


Backend runs on:

http://127.0.0.1:8000/

5. Frontend Setup

No build tools required — open frontend/index.html in VS Code Live Server or your browser.

🧠 Algorithm Explanation

The Task Analyzer uses a weighted multi-factor scoring algorithm designed to rank tasks based on the combination of urgency, importance, effort, and dependency impact. Every task is processed through a customizable strategy that assigns different weights to these attributes.

1. Urgency

Urgency is primarily derived from the task's due date.
Tasks with near deadlines receive higher urgency scores.
If a task has no due date, urgency defaults to a moderate baseline.

2. Importance

This value is user-controlled (1–10 scale).
Higher importance directly boosts the priority score.
This allows users to manually influence what matters most.

3. Estimated Effort

Effort works inversely—tasks requiring many hours receive a lower score.
This helps push easier, high-value tasks to the top if the strategy favors speed.

4. Dependencies

Dependencies affect priority by increasing the weight for tasks that unlock other tasks.
A task with many dependents becomes slightly more important, but not overwhelmingly so, to prevent dependency chains from dominating the score.

Scoring Formula

Each factor generates a normalized value between 0 and 1. These are multiplied by the strategy weights:

final_score = 
  urgency_score * W_urgency +
  importance_score * W_importance +
  (1 - effort_score) * W_effort +
  dependency_score * W_dependency

Strategy Modes

Different strategies shift how weights are applied:

Smart Strategy

Balanced across all dimensions (urgency, importance, effort, dependencies).
Ideal for general prioritization.

Fast Strategy

Emphasizes quick wins by giving high weight to low-effort tasks.
Best when deadlines are far but progress needs momentum.

Impact Strategy

Maximizes long-term value by heavily prioritizing importance.

Deadline Strategy

Focuses on urgent tasks with rapidly approaching due dates.

Interpretation

The system generates:

A numeric score (0–100)

A text explanation describing why the task got that score

Visual color-coded badges based on high / medium / low priority

This combination ensures the algorithm is both transparent and actionable, helping users make better decisions reliably.

⚙️ Design Decisions
1. JSON Input for Bulk Tasks

Instead of forcing the user to manually enter each task, JSON support enables easy batch creation. Arrays were chosen for simplicity and compatibility.

2. Weighted Strategy System

A simple scoring function would be too rigid.
Weights provide flexibility and allow switching modes without rewriting logic.

3. Dependency Handling

Dependencies were kept lightweight — as IDs rather than relational models — to ensure both frontend and backend remain fast and simple.

4. Django Backend + Vanilla JS Frontend

Chosen for:

Fast development
Clear separation of logic
Easy API integration
Simpler debugging

🕒 Time Breakdown
Task	Time Spent
Project setup (Django + Frontend)	2 hours
JSON Task Loader + Form Handling	1.5 hours
Priority Algorithm Design	2.5 hours
API Integration	1 hour
UI / Display + Styling	1 hour
Testing + Debugging JSON issues	45 minutes
README + Documentation	45 minutes
Total	~9 hours


🎁 Bonus Challenges Completed

✔ Added customizable strategie
✔ Implemented a dependency-based scoring component
✔ JSON bulk import for tasks
✔ Detailed reasoning/explanation for each ranked task
✔ Score-based visual classification (high, medium, low)

🚀 Future Improvements

Add user accounts with saved task lists
Add Gantt chart or task timeline visualization
Improve dependency analysis with graph algorithms (DAG validation)
Add drag-and-drop task ordering
Add ability to export results as PDF/CSV
Add machine learning to automatically predict importance or effort
Add dark mode + polished UI components
Support task collaboration (multiple users)
