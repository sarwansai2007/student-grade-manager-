from flask import Flask, request, render_template, redirect, url_for
from pymongo import MongoClient

app = Flask(__name__, template_folder="templates")
app.secret_key = "replace-with-secure-key"

client = MongoClient("mongodb://localhost:27017/")
db = client["school"]
collection = db["students"]

def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        marks = int(request.form["marks"])
        grade = calculate_grade(marks)

        collection.insert_one({
            "name": name,
            "marks": marks,
            "grade": grade
        })

        return redirect("/")

    students = list(collection.find())
    return render_template("index.html", students=students)

if __name__ == "__main__":
    app.run(debug=True)