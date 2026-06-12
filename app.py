from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
from models import db, SequenceResult
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
CORS(app)

with app.app_context():
    db.create_all()

# -------------------------
# FRONTEND ROUTE
# -------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -------------------------
# GET ALL SAMPLES
# -------------------------
@app.route("/api/samples", methods=["GET"])
def get_samples():
    samples = db.session.query(SequenceResult.sample_id).distinct().all()
    return jsonify([s[0] for s in samples])


# -------------------------
# GET RESULTS BY SAMPLE
# -------------------------
@app.route("/api/results/<sample_id>", methods=["GET"])
def get_results(sample_id):
    results = SequenceResult.query.filter_by(sample_id=sample_id).all()

    output = []
    for r in results:
        output.append({
            "tool": r.tool,
            "metric_name": r.metric_name,
            "metric_value": r.metric_value,
            "created_at": str(r.created_at)
        })

    return jsonify(output)


# -------------------------
# ADD RESULT (for pipeline use)
# -------------------------
@app.route("/api/results", methods=["POST"])
def add_result():
    data = request.json

    new_result = SequenceResult(
        sample_id=data["sample_id"],
        tool=data["tool"],
        metric_name=data["metric_name"],
        metric_value=data["metric_value"]
    )

    db.session.add(new_result)
    db.session.commit()

    return jsonify({"message": "Result added"}), 201


if __name__ == "__main__":
    app.run(debug=True)