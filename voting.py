from flask import Flask, render_template, request

app = Flask(__name__)

candidates = {
    "1": "Adil Shareef",
    "2": "Affan",
    "3": "Ahmed Raza"
}

@app.route("/", methods=["GET", "POST"])
def vote():
    message = ""
    if request.method == "POST":
        voter_id = request.form["voter_id"]
        choice = request.form["choice"]
        message = "✅ Vote submitted successfully!"

    return render_template(
        "vote.html",
        candidates=candidates,
        message=message
    )

if __name__ == "__main__":
    app.run(debug=True)