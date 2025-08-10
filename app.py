import os
from flask import Flask, render_template, request
from openai import OpenAI

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        branch = request.form["branch"]
        mos = request.form["mos"]
        skills = request.form["skills"]
        desired_field = request.form["desired_field"]

        prompt = f"""
        You are a career counselor for military veterans.
        The user served in the {branch} as a {mos}.
        Skills: {skills}
        Desired field: {desired_field}

        Suggest 5 civilian job titles that match their skills, and for each:
        - Why it matches
        - One résumé tip
        - A recommended certification (if any)
        Respond in bullet points.
        """

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=prompt
        )

        output_text = response.output_text
        return render_template("results.html", results=output_text)

    return render_template("index.html")
