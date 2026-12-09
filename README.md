# ai-operations-resolution-platform
Investigates synthetic financial transaction failures, retrieves operational knowledge, calls backend services, explains likely causes, and proposes resolutions requiring human approval.

Installation of packages- python -m pip install \
  fastapi \
  "uvicorn[standard]" \
  openai \
  pydantic \
  python-dotenv \
  pytest \
  httpx

  python -m pip freeze > requirements.txt
Run this app locally - uvicorn app.main:app --reload --port 8000
Swagger page - http://127.0.0.1:8000/docs?utm_source=chatgpt.com#/

Run tests - python -m pytest tests/ -v

