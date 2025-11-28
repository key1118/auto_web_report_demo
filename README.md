# Web記事 自動レポート生成ツール（デモ2）
外部ニュース記事(今回はgigazine)からタイトル•本文を自動抽出し、AIが要約•重要ポイント•レポート生成を行うでもアプリになっています。

Streamlit ベースで動作し、市場調査・競合分析・ニュースモニタリングの初期工程を自動化します。

## 主な機能
1. Webページの自動スクレイピング
指定したurlからタイトル、本文を抽出します。

2. AIによる記事の要約
記事の本質をつかんだ読みやすい要約を生成します。

3. 重要ポイント抽出(箇条書き)
レポート資料にそのまま貼れる「ポイントまとめ」を生成します。

4. 自動レポート姿勢(丁寧な文章形式)
タイトル + 要約 + 重要ポイント をまとめて企業向けレポートとして整形します

5. レポートのダウンロード
TXT形式でその場で保存可能。

## セットアップ
1. 仮想環境を作成
```python
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
```
2. 必要パッケージをインストール
```python
pip install -r requirements.txt
```
3. .env ファイルを作成
```python
OPENAI_API_KEY=ここにAPIキー
```

## 使い方
1. 入力欄に GIGAZINE などの記事URLを貼る
2. 「レポート生成」ボタンを押す
3.  
    - 記事タイトル 
    - 本文（抜粋）
    - AI要約
    - 重要ポイント
    - 完成レポート
    
    が順番に表示される

4. TXTとしてレポートをダウンロード可能

## ファイル構成
```
demo2_auto_report/
├── app2.py           # Streamlit UI
├── scraper.py        # HTMLスクレイピング
├── reporter.py       # 要約・ポイント抽出・レポート生成
├── requirements.txt
├── .env (自分で作成)
└── venv/ (ignore)
```

## 使用技術
- Python
- Streamlit
- BeautifulSoup4
- requests
- OpenAI API(gpt-4o-mini)
- dotenv

## このツールが解決する課題
- ニュースチェックの時間削減
- 調査資料の作成工数削減
- “内容が頭に入りづらい資料”の軽減
- 社内共有向けのレポート自動化

## 今後のアップデート
- 複数URLをまとめて一括レポート化
- RSS連携（毎日のニュース自動分析）
- CSV／Excel出力
- 感情分析やポジネガ分類
- API化（社内システムに組み込み可能

## 開発者

[小松慶太朗]
- Python / LLM / 自動化ツール
- スクレイピング
- Streamlit / Back-end
- 業務効率化ツールの開発

## お問い合わせ
業務に合わせたカスタマイズ開発も対応可能です
お気軽にご連絡ください

メール: kin29sasuke@outlook.com