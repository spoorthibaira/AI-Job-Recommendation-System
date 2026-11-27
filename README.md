# AI-Powered Job Recommendation System

A beginner-friendly Flask web application that recommends sample jobs based on the skills entered by a user.

## Features
- Enter skills separated by commas.
- Ranks sample jobs by skill similarity.
- Shows an estimated match percentage.
- Simple responsive web interface.
- Uses TF-IDF and cosine similarity from scikit-learn.

## Requirements
- Python 3.10 or newer
- Internet connection for the first-time package installation

## How to run on Windows

1. Extract the ZIP file.
2. Open the extracted `AI_Job_Recommendation_System` folder.
3. Click the folder address bar, type `cmd`, and press Enter.
4. Create a virtual environment (recommended):

   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

5. Install the packages:

   ```bash
   pip install -r requirements.txt
   ```

6. Start the application:

   ```bash
   python app.py
   ```

7. Open this address in your browser:

   http://127.0.0.1:5000

## Try these sample skills
`python, sql, excel, pandas`

Or:

`html, css, javascript, react`

## Project note
This is a student prototype using a small sample job dataset. The match score is a text-similarity estimate, not a guarantee of being qualified or hired. Add verified job listings and more fields before using it for real recruitment.
