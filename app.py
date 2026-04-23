"""
This application demonstrates a simple AJAX workflow using Flask.

The main page ("/") displays a dropdown menu of instructors. When the user selects
an instructor, JavaScript (ajax.js) sends an asynchronous GET request to the
Flask route "/info" with the selected name as a query parameter.

The Flask backend processes this request, retrieves the corresponding instructor
information, and returns a small HTML snippet (including text and an image).

The JavaScript then updates a portion of the page (a <div>) with this response,
without reloading the entire page.
"""

from flask import Flask, render_template, request

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/info")
def info():
    name = request.args.get("name", "").lower()

    instructors = {
        "parag": {
            "name": "Parag",
            "title": "Lecturer",
            "area": "Programming and computing",
            "office": "1 Park Place, room 634",
            "image": "parag.jpg",
        },
        "kiril": {
            "name": "Kiril",
            "title": "Lecturer",
            "area": "Software Engineering and Data Science",
            "office": "25 Park Place, room 750",
            "image": "kiril.jpg",
        },
        "omar": {
            "name": "Omar",
            "title": "PhD Student",
            "area": "Programming and web development",
            "office": "1 Park Place, room 630",
            "image": "omar.jpg",
        },
    }

    person = instructors.get(name)

    if not person:
        return "<p>No information available.</p>"

    return f"""
    <h3>{person["name"]}</h3>
    <img src="/static/images/{person["image"]}" alt="{person["name"]}" class="profile-image">
    <p><strong>Role:</strong> {person["title"]}</p>
    <p><strong>Area:</strong> {person["area"]}</p>
    <p><strong>Office:</strong> {person["office"]}</p>
    """


# if __name__ == "__main__":
#     app.run(debug=True)

if __name__ == "__main__":
    app.run()