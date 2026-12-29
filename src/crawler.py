import time
import json
import requests

from pathlib import Path
from datetime import datetime
from bs4 import BeautifulSoup

from gemini import analyze_article
from term_matcher import (
    load_terms,
    find_matched_terms,
    save_glossary_json
)


# =====================================================
# 프로젝트 경로
# =====================================================

BASE_DIR = Path(__file__).resolve().parent.parent

NEWS_JSON_PATH = (
    BASE_DIR
    / "data"
    / "news.json"
)

FAILURES_DIR = (
    BASE_DIR
    / "data"
    / "failures"
)


# =====================================================
# 웹 요청 헤더
# =====================================================

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 "
        "Chrome/151 Safari/537.36"
    )
}


# =====================================================
