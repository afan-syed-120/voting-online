from flask import Flask, render_template, request
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB Atlas URI
# MONGO_URI = "mongodb+srv://voting_user:RAGHIBUDDIN@cluster0.yysot19.mongodb.net/voting_db"

#mongodb+srv://voting_user:iIHt63TX4xZx9PhV@cluster0.yysot19.mongodb.net/?appName=Cluster0
MONGO_URI = "mongodb://localhost:27017/"
# MONGO_URI = "mongodb://localhost:27017/"
client = MongoClient(MONGO_URI)
db = client.online_voting
votes = db.votes

# Candidates
candidates = ["Adil Shareef", "Affan", "Ahmed Raza"]

# Front page
@app.route("/")
def home():
    votes = []
    records = db.votes.find()
    for r in records:
        votes.append(r)
    return render_template("index.html")

# Voting page
@app.route("/vote", methods=["GET", "POST"])
def vote():
    msg = ""
    if request.method == "POST":
        voter_id = request.form.get("voter_id")
        candidate = request.form.get("candidate")

        if votes.find_one({"voter_id": voter_id}):
            msg = "You have already voted"
        else:
            votes.insert_one({"voter_id": voter_id, "candidate": candidate})
            msg = "Vote submitted successfully"

    return render_template("vote.html", candidates=candidates, msg=msg)

# Admin result page
@app.route("/admin", methods=["GET", "POST"])
def admin():
    results = {}
    msg = ""
    if request.method == "POST":
        password = request.form.get("password")
        if password == "CAKEKU18":
            for c in candidates:
                count = votes.count_documents({"candidate": c})
                results[c] = count
        else:
            msg = "Wrong password!"
    return render_template("result.html", results=results, msg=msg)

# 🔴 FINAL RUN: safe for Windows + no reloader
if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)