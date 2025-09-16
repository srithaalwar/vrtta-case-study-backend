# Backend – Sustainability Scoring API (Flask)

This is the backend service for the **Vṛtta Case Study**.  
It provides REST endpoints to compute sustainability scores for products, store submissions, and summarize results.

---

##  Setup & Run Locally

### 1. Create Virtual Environment
```bash
cd backend
python -m venv venv

2. Activate Virtual Environment

On Windows (PowerShell):

venv\Scripts\activate


On Mac/Linux:

source venv/bin/activate

3. Install Dependencies
pip install -r requirements.txt

4. Run Flask App
python app.py

API Endpoints
POST /score

Submit a product and calculate its sustainability score.

Request Example

{
  "product_name": "Smartphone",
  "materials": ["aluminum", "plastic", "glass", "lithium battery"],
  "weight_grams": 180,
  "transport": "air",
  "packaging": "recyclable",
  "gwp": 12.0,
  "cost": 600.0,
  "circularity": 40.0
}


Response Example

{
  "product_name": "Smartphone",
  "sustainability_score": 62.5,
  "rating": "C",
  "suggestions": ["Avoid air transport", "Improve circularity"]
}

GET /history

Fetch recent submissions (latest 50).

Response Example

[
  {
    "id": 1,
    "product_name": "Reusable Bottle",
    "score": 72.5,
    "rating": "B",
    "suggestions": ["Avoid plastic use"],
    "created_at": "2025-09-16T10:45:30"
  }
]

GET /score-summary

Get statistics across all submitted products.

Response Example

{
  "total_products": 12,
  "average_score": 68.3,
  "ratings": { "A": 2, "B": 5, "C": 4, "D": 1 },
  "top_issues": ["Plastic used", "Air transport", "Non-recyclable packaging"]
}

Features

Flask + SQLite backend

Input validation with Pydantic

Error handling for bad requests & DB errors

Sustainability scoring with configurable rules

Ready for frontend integration
