from flask import Flask, render_template

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/students")
def students():

    data = [
        {
            "name": "Jan Novak",
            "class": "4.A",
            "result": "Prospel"
        },
        {
            "name": "Petra Svobodova",
            "class": "4.B",
            "result": "Vyznamenani"
        },
        {
            "name": "Tomas Dvorak",
            "class": "4.C",
            "result": "Neprospel"
        }
    ]

    return render_template("students.html", students=data)


@app.route("/contact")
def contact():
    return render_template("contact.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
