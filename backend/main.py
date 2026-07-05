"""
OpenGraph link preview scraper
"""

from fastapi import FastAPI
import import re
import json
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json

app = FastAPI(title="link-previewer", description="OpenGraph link preview scraper")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
async def health():
    return {"status": "ok", "project": "link-previewer"}


@app.get("/api/info")
async def info():
    return {"name": "link-previewer", "description": "OpenGraph link preview scraper"}
