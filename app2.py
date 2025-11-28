# app2.py

import streamlit as st
from scraper import fetch_page_text
from reporter import generate_report

st.title("Web記事 自動レポート生成ツール（デモ2）")
st.write("URLを入力すると、記事を取得してAIが要約＆レポート化します。")

url = st.text_input("分析したいニュース記事のURLを入力してください")

if st.button("レポート生成"):
    if not url:
        st.error("URLを入力してください。")
        st.stop()

    st.info("Webページを取得中...")

    # 1. スクレイピング
    try:
        scraped = fetch_page_text(url)
        title = scraped["title"]
        body = scraped["body"]
        st.success("記事の取得に成功しました！")
    except Exception as e:
        st.error(f"ページ取得でエラー: {e}")
        st.stop()

    st.subheader("記事タイトル")
    st.write(title)

    st.subheader("本文（抜粋）")
    st.write(body[:600] + " ...")  # 全文長すぎるとUI崩れるので先頭だけ

    # 2. AIレポート生成
    st.info("AIがレポートを作成中...")

    try:
        result = generate_report(title, body)
    except Exception as e:
        st.error(f"AIレポート生成でエラー: {e}")
        st.stop()

    st.success("レポート生成完了！")

    # 3. 結果表示
    st.subheader("要約")
    st.write(result["summary"])

    st.subheader("重要ポイント")
    st.write(result["points"])

    st.subheader("最終レポート")
    st.write(result["report"])

    # 4. ダウンロード
    st.download_button(
        label="レポートをダウンロード",
        data=result["report"],
        file_name="report.txt",
        mime="text/plain"
    )
