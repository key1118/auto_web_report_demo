# reporter.py

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SUMMARY_PROMPT = """
以下の記事本文を3〜5行で要約してください。
わかりやすく、重要なポイントを含めてまとめてください。

【本文】
{body}
"""

POINTS_PROMPT = """
以下の記事本文から、重要なポイントを5つ箇条書きで抽出してください。
要点を短く、企業のレポートで使えるようにしてください。

【本文】
{body}
"""

REPORT_PROMPT = """
以下の情報を元に、企業の報告書として読める形式のレポートを生成してください。

= タイトル =
{title}

= 要約 =
{summary}

= 重要ポイント =
{points}

文章は丁寧で自然な日本語で、200〜300文字程度にまとめてください。
"""

def generate_report(title: str, body: str) -> dict:
    try:
        # 要約
        summary = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": SUMMARY_PROMPT.format(body=body)}],
            max_completion_tokens=300
        ).choices[0].message.content.strip()

        # 重要ポイント
        points = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": POINTS_PROMPT.format(body=body)}],
            max_completion_tokens=300
        ).choices[0].message.content.strip()

        # 最終レポート
        final_report = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{
                "role": "user",
                "content": REPORT_PROMPT.format(
                    title=title,
                    summary=summary,
                    points=points
                )
            }],
            max_completion_tokens=400
        ).choices[0].message.content.strip()

        return {
            "summary": summary,
            "points": points,
            "report": final_report
        }

    except Exception as e:
        raise RuntimeError(f"レポート生成でエラー発生: {e}")
