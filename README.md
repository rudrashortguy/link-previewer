# link-previewer

OpenGraph link preview scraper

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, beautifulsoup4, httpx, pydantic

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t link-previewer .
docker run -p 8000:8000 link-previewer
```
