from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Load datasets
careers_df = pd.read_csv("career_data/careers.csv")
skills_df = pd.read_csv("career_data/skills.csv")
roadmap_df = pd.read_csv("career_data/roadmap.csv")


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Login Page
@app.route("/login")
def login():
    return render_template("login.html")


# Dashboard Page
@app.route("/dashboard")
def dashboard():

    total_careers = len(careers_df)

    highest_salary = careers_df["Salary"].max()

    top_career = careers_df.loc[
        careers_df["Salary"].idxmax(),
        "Career"
    ]

    return render_template(
        "dashboard.html",
        total_careers=total_careers,
        highest_salary=highest_salary,
        top_career=top_career
    )


# Assessment Page
@app.route("/assessment")
def assessment():
    return render_template("assessment.html")


# Result Page
@app.route("/result")
def result():

    recommendations = [
        {"career": "AI Engineer", "score": 95},
        {"career": "Data Scientist", "score": 92},
        {"career": "Machine Learning Engineer", "score": 88}
    ]

    return render_template(
        "result.html",
        recommendations=recommendations
    )


# Skills Page
@app.route("/skills")
def skills():

    ai_skills = skills_df[
        skills_df["Career"] == "AI Engineer"
    ]["Skill"].tolist()

    return render_template(
        "skills.html",
        skills=ai_skills
    )


# Roadmap Page
@app.route("/roadmap")
def roadmap():
    roadmap_data = roadmap_df["Topics"].dropna().tolist()
    return render_template("roadmap.html", roadmap=roadmap_data)


# Salary Page
@app.route("/salary")

def salary():

    salary_data = careers_df.to_dict(
        orient="records"
    )

    return render_template(
        "salary.html",
        salary_data=salary_data
    )


# About Page
@app.route("/about")
def about():
    return render_template("about.html")


# Run Application
if __name__ == "__main__":
    app.run(debug=True)