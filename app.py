from flask import Flask, render_template, request
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)

# Sample job data. You can add more jobs to this list.
JOBS = [
    {
        "title": "Python Developer",
        "company": "TechNova",
        "location": "Hyderabad",
        "skills": "python flask django sql git problem solving",
        "description": "Build and maintain Python applications and web services."
    },
    {
        "title": "Data Analyst",
        "company": "InsightWorks",
        "location": "Bengaluru",
        "skills": "python sql excel power bi statistics data visualization",
        "description": "Analyze datasets and create reports to support decisions."
    },
    {
        "title": "Frontend Developer",
        "company": "PixelCraft",
        "location": "Chennai",
        "skills": "html css javascript react responsive design git",
        "description": "Create attractive and responsive websites."
    },
    {
        "title": "Machine Learning Intern",
        "company": "AIMinds",
        "location": "Remote",
        "skills": "python machine learning pandas numpy scikit learn statistics",
        "description": "Prepare data and build beginner-level machine learning models."
    },
    {
        "title": "Java Developer",
        "company": "CodeBridge",
        "location": "Pune",
        "skills": "java spring boot sql oops rest api git",
        "description": "Develop backend applications using Java and Spring Boot."
    },
    {
        "title": "Database Assistant",
        "company": "DataNest",
        "location": "Hyderabad",
        "skills": "sql mysql database management python excel",
        "description": "Maintain databases, write queries, and check data quality."
    },
    {
        "title": "UI/UX Design Intern",
        "company": "DesignLoop",
        "location": "Remote",
        "skills": "figma ui ux wireframing prototyping creativity design",
        "description": "Design user-friendly screens and interactive prototypes."
    },
    {
        "title": "Cybersecurity Trainee",
        "company": "SecureNet",
        "location": "Mumbai",
        "skills": "networking linux security python cyber security problem solving",
        "description": "Learn security monitoring and basic vulnerability analysis."
    }
]

def recommend_jobs(user_skills):
    """Rank jobs using TF-IDF and cosine similarity."""
    documents = [user_skills] + [job["skills"] for job in JOBS]
    vectors = TfidfVectorizer().fit_transform(documents)
    scores = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

    results = []
    for job, score in zip(JOBS, scores):
        item = job.copy()
        item["match"] = round(float(score) * 100)
        results.append(item)

    return sorted(results, key=lambda x: x["match"], reverse=True)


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

    return render_template(
        "index.html",
        recommendations=recommendations,
        entered_skills=entered_skills,
        searched=searched
    )


if __name__ == "__main__":
    app.run(debug=True)
