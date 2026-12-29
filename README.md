<div align="center">

# 📰 3줄경제

**복잡한 경제 뉴스, 핵심만 간편하게.**

주요 경제 기사를 수집하고 핵심 내용과 경제용어를 정리하는 개인 프로젝트입니다.

![Python](https://img.shields.io/badge/Python-3.10-3776AB?style=flat-square&logo=python&logoColor=white)
![Gemini API](https://img.shields.io/badge/Gemini_API-4285F4?style=flat-square&logo=googlegemini&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub_Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Cloudflare Pages](https://img.shields.io/badge/Cloudflare_Pages-F38020?style=flat-square&logo=cloudflare&logoColor=white)

**[서비스 바로가기](https://3line-economy.pages.dev/)**

</div>

## 프로젝트 소개

경제 뉴스는 기사 내용이 길고 익숙하지 않은 용어가 많아 꾸준히 읽기 어렵습니다. 이동 중에도 핵심 사건과 경제적 맥락을 빠르게 파악할 수 있도록 뉴스 수집부터 요약, 용어 설명, 웹페이지 갱신까지 자동화했습니다.

데이터 수집·가공과 자동화 파이프라인을 직접 설계하고 운영하는 경험을 쌓기 위한 프로젝트이기도 합니다.

## 주요 기능

| 기능 | 내용 |
| :--- | :--- |
| 뉴스 수집 | 주요 경제 뉴스 최대 9건의 기사 목록과 본문을 Python으로 수집 |
| 기사 분석 | Gemini API를 활용해 핵심 사건과 중요성을 요약 |
| 경제용어 매칭 | 경제용어 사전 **3,029개**를 활용해 관련 용어를 탐색하고 기사별 핵심 키워드 선정 |
| 웹 서비스 | 가공 결과를 JSON에 저장하고 카드형 웹페이지에서 제공 |
| 정기 갱신 | GitHub Actions로 자동 실행되도록 설정 |

## 데이터 처리 흐름

```mermaid
flowchart LR
    A[경제 뉴스 수집] --> B[기사 본문 파싱]
    B --> C[경제용어 매칭]
    C --> D[Gemini API 분석]
    D --> E[JSON 저장]
    E --> F[웹페이지 제공]
    G[GitHub Actions] -. 정기 실행 .-> A
    B -. 실패 기록 .-> H[오류 로그]
    D -. 실패 기록 .-> H
```

## 기술 스택

| 구분 | 사용 기술 |
| :--- | :--- |
| 데이터 수집·가공 | Python, requests, BeautifulSoup, CSV, JSON |
| AI 분석 | Gemini API |
| 자동화 | GitHub Actions |
| 프론트엔드 | HTML, CSS, JavaScript |
| 배포 | Cloudflare Pages |

## 문제 해결 및 개선

- **요청 오류 대응:** 요청 실패 시 5초, 10초 간격으로 재시도하여 최초 요청을 포함해 최대 3회 요청합니다.
- **실패 데이터 관리:** 본문 수집 또는 요약 실패 시 사유 코드를 날짜별 JSON 파일에 기록합니다.
- **용어 매칭 개선:** 띄어쓰기 차이와 영문 별칭을 고려해 기사 내 경제용어를 탐색합니다.
- **API 키 관리:** 환경변수와 GitHub Actions Secrets를 사용하며 `.env` 파일은 Git에서 제외합니다.

외부 요청이나 분석 오류로 갱신이 실패할 수 있어, 실패 로그를 바탕으로 운영 안정성을 점검하고 있습니다.

## 프로젝트 구조

```text
3line-economy/
├── .github/workflows/daily-news.yml  # 자동 갱신 워크플로
├── src/
│   ├── crawler.py                    # 뉴스 수집·재시도·실패 기록
│   ├── gemini.py                     # 기사 요약 및 키워드 생성
│   └── term_matcher.py               # 경제용어 사전 로딩·매칭
├── data/
│   ├── terms.csv                    # 경제용어 사전
│   ├── news.json                    # 최신 가공 결과
│   ├── glossary.json                # 웹페이지용 용어 설명
│   └── failures/                    # 일자별 수집·분석 실패 기록
├── index.html                       # 카드형 웹페이지
└── requirements.txt                 # Python 의존성
```

## 실행 방법

```bash
pip install -r requirements.txt
```

프로젝트 루트에 `.env` 파일을 생성하고 본인의 Gemini API 키를 `GEMINI_API_KEY` 환경변수로 설정합니다. 실제 키가 포함된 `.env` 파일은 커밋하지 않습니다.

```bash
python src/crawler.py
```

## 담당 역할

개인 프로젝트로서 서비스 기획, 데이터 수집·가공 흐름 설계, 용어 매칭 기준과 출력 형식 정의, 기능 검증 및 배포·운영을 진행했습니다. 기술 구현에는 AI 코딩 도구를 보조적으로 활용했으며, 구현 결과를 테스트하고 개선 방향을 결정했습니다.

---

> AI 요약은 기사 이해를 돕기 위한 참고 자료입니다. 상세 내용은 제공되는 뉴스 원문 링크에서 확인할 수 있습니다.
