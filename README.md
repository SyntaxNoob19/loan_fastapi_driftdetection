# loan_fastapi_driftdetection


Test API
Run FastAPI:
uvicorn main:app --reload
Go to Swagger UI:
http://127.0.0.1:8000/docs

Test /predict endpoint
Input:
{
  "income": 50000,
  "loan_amount": 200000,
  "credit_score": 700
}
Output:
{
  "loan_approved": 1
}

Test /drift endpoint
Input (new batch of data):
[
  {"income":80000,"loan_amount":300000,"credit_score":720},
  {"income":150000,"loan_amount":600000,"credit_score":780}
]
Output:
{
  "income": {"statistic": 0.8, "p_value": 0.01, "drift_detected": true},
  "loan_amount": {"statistic": 0.7, "p_value": 0.02, "drift_detected": true},
  "credit_score": {"statistic": 0.2, "p_value": 0.5, "drift_detected": false}
}

 How It Works
1.	/predict → Gives loan approval prediction
2.	/drift → Compares incoming data with reference data to detect drift
