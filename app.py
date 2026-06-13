from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clinic.db'
db = SQLAlchemy(app)

class Patient(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    disease = db.Column(db.String(200))

@app.route("/")
def home():
    patients = Patient.query.all()
    html = "<h2>Cloud Clinic System</h2><form method='POST' action='/add'>Name: <input name='name' required><br><br>Disease: <input name='disease' required><br><br><button>Save</button></form><hr><h3>All Patients:</h3>"
    for p in patients:
        html += f"<p>{p.id}. {p.name} - {p.disease}</p>"
    return html

@app.route("/add", methods=["POST"])
def add():
    name = request.form["name"]
    disease = request.form["disease"]
    db.session.add(Patient(name=name, disease=disease))
    db.session.commit()
    return "Saved! <a href='/'>Back</a>"

if __name__ == "__main__":
    with app.app_context():
      db.create_all()
    app.run(host="0.0.0.0", port=5000)