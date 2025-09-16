from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.exc import SQLAlchemyError

from models import db, ProductSubmission
from schema import ScoreRequest
from scoring import compute_score, assign_rating, generate_suggestions

import json

app = Flask(__name__)
CORS(app)

# SQLite config
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db.init_app(app)


@app.route("/")
def home():
    return {"message": "Flask API is running!"}


@app.route("/score", methods=["POST"])
def score():
    try:
        # validate input with Pydantic
        data = request.get_json()
        validated = ScoreRequest(**data)

        # compute score
        score_val = compute_score(
            validated.gwp,
            validated.circularity,
            validated.cost,
        )
        rating = assign_rating(score_val)
        suggestions = generate_suggestions(validated.dict())

        # save to DB
        submission = ProductSubmission(
            product_name=validated.product_name,
            materials=json.dumps(validated.materials),
            weight_grams=validated.weight_grams,
            transport=validated.transport,
            packaging=validated.packaging,
            gwp=validated.gwp,
            cost=validated.cost,
            circularity=validated.circularity,
            sustainability_score=score_val,
            rating=rating,
            suggestions=json.dumps(suggestions),
        )
        db.session.add(submission)
        db.session.commit()

        return jsonify({
            "product_name": validated.product_name,
            "sustainability_score": score_val,
            "rating": rating,
            "suggestions": suggestions
        })

    except ValueError as ve:
        return jsonify({"error": str(ve)}), 400
    except SQLAlchemyError as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/history", methods=["GET"])
def get_history():
    submissions = ProductSubmission.query.order_by(ProductSubmission.id.desc()).limit(50).all()
    history = []
    for s in submissions:
        history.append({
            "id": s.id,
            "product_name": s.product_name,
            "score": s.sustainability_score,
            "rating": s.rating,
            "suggestions": json.loads(s.suggestions or "[]"),
            "created_at": s.created_at.isoformat()
        })
    return jsonify(history)


@app.route("/score-summary", methods=["GET"])
def score_summary():
    submissions = ProductSubmission.query.all()
    if not submissions:
        return jsonify({
            "total_products": 0,
            "average_score": 0.0,
            "ratings": {"A": 0, "B": 0, "C": 0, "D": 0},
            "top_issues": []
        })

    total = len(submissions)
    avg_score = round(sum(s.sustainability_score for s in submissions) / total, 2)

    ratings = {"A": 0, "B": 0, "C": 0, "D": 0}
    issue_counts = {}

    for s in submissions:
        ratings[s.rating] += 1
        for issue in json.loads(s.suggestions or "[]"):
            issue_counts[issue] = issue_counts.get(issue, 0) + 1

    top_issues = sorted(issue_counts, key=issue_counts.get, reverse=True)[:5]

    return jsonify({
        "total_products": total,
        "average_score": avg_score,
        "ratings": ratings,
        "top_issues": top_issues
    })


if __name__ == "__main__":
    with app.app_context():
        db.create_all()   # ✅ ensures SQLite tables exist
    app.run(debug=True, port=5000)
