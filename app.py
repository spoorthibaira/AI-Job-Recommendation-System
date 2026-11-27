
from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from database import (
    create_tables,
    get_all_jobs,
    save_search,
    get_search_history
)

app = Flask(__name__)

create_tables()


def recommend_jobs(user_skills):
    jobs = get_all_jobs()

    documents = [
        user_skills + " " + job[4] + " " + job[5]
        for job in jobs
    ]

    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(
        [user_skills] + documents
    )

    scores = cosine_similarity(
        vectors[0:1], vectors[1:]
    )[0]

    results = []

    for job, score in zip(jobs, scores):
        results.append({
            "title": job[1],
            "company": job[2],
            "location": job[3],
            "skills": job[4],
            "description": job[5],
            "match": round(float(score) * 100)
        })

    return sorted(
        results,
        key=lambda x: x["match"],
        reverse=True
    )


@app.route("/", methods=["GET", "POST"])
def home():
    recommendations = []
    entered_skills = ""
    searched = False

    if request.method == "POST":
        entered_skills = request.form.get("skills", "").strip()
        searched = True

        if entered_skills:
            recommendations = recommend_jobs(entered_skills)
            save_search(entered_skills)

    history = get_search_history()

    return render_template(
        "index.html",
        recommendations=recommendations,
        entered_skills=entered_skills,
        searched=searched,
        history=history
    )


if __name__ == "__main__":
    app.run(debug=True)
