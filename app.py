from flask import Flask, request, render_template, send_file
import pandas as pd
import requests as r
from bs4 import BeautifulSoup
import os
from io import BytesIO

app = Flask(__name__)

def scrape_socials(df):
    headers = {"User-Agent": "Mozilla/5.0"}

    insta_results = []
    linkedin_results = []

    for url in df["Websites"]:
        try:
            response = r.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(response.text, "html.parser")

            insta = "Not Found"
            linkedin = "Not Found"

            for a in soup.find_all("a", href=True):
                link = a["href"].lower()

                if "instagram.com" in link and insta == "Not Found":
                    insta = a["href"].split("?")[0]

                if "linkedin.com" in link and linkedin == "Not Found":
                    linkedin = a["href"].split("?")[0]

                if insta != "Not Found" and linkedin != "Not Found":
                    break

            insta_results.append(insta)
            linkedin_results.append(linkedin)

        except:
            insta_results.append("Error")
            linkedin_results.append("Error")

    df["Instagram"] = insta_results
    df["LinkedIn"] = linkedin_results

    return df


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("file")

        if not file or file.filename == "":
            return "No file uploaded.", 400

        if not file.filename.endswith(".csv"):
            return "Only CSV files are allowed.", 400

        try:
            df = pd.read_csv(file)
        except Exception:
            return "Could not read CSV file. Make sure it is a valid CSV.", 400

        if "Websites" not in df.columns:
            return "CSV must have a 'Websites' column.", 400

        df = scrape_socials(df)

        output = BytesIO()
        df.to_csv(output, index=False)
        output.seek(0)

        return send_file(output, as_attachment=True, download_name="output.csv", mimetype="text/csv")

    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)  # Set debug=False in production
