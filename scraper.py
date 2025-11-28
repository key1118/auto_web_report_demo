import requests
from bs4 import BeautifulSoup

def fetch_page_text(url: str) -> dict:
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except Exception as e:
        raise RuntimeError(f"ページ取得に失敗しました: {e}")

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.string.strip() if soup.title else ""

    paragraphs = soup.find_all("p")
    body = "\n".join(
        [p.get_text().strip() for p in paragraphs if p.get_text().strip()]
    )

    if not body:
        raise ValueError("本文を抽出できませんでした。")

    return {
        "title": title,
        "body": body
    }
