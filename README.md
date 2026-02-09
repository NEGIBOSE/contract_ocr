# 契約書管理システム

契約書PDFおよび画像を管理し、OCRによってテキストを抽出するWebアプリケーション。

## 機能

- 契約書ファイル（PDF/画像）のアップロード・管理
- OCRによるテキスト抽出
- OCR結果の編集・保存
- ファイルプレビュー表示
- 契約書一覧・詳細表示

## 対応ファイル形式

| 種別 | 拡張子 |
|------|--------|
| PDF | `.pdf` |
| 画像 | `.png`, `.jpg`, `.jpeg`, `.gif`, `.bmp`, `.tiff`, `.tif` |

## 動作環境

- Python 3.10+
- Django 4.2+
- Tesseract OCR

## セットアップ

### 1. Tesseract OCRのインストール

Windows:
1. [Tesseract インストーラー](https://github.com/UB-Mannheim/tesseract/wiki)からダウンロード
2. インストール時に「Japanese」言語パックを選択
3. デフォルトパス: `C:\Program Files\Tesseract-OCR\tesseract.exe`

### 2. Popplerのインストール（PDF対応に必要）

Windows:
1. [Poppler for Windows](https://github.com/oschwartz10612/poppler-windows/releases)からダウンロード
2. 解凍して任意の場所に配置（例: `C:\poppler`）
3. 環境変数PATHに `C:\poppler\Library\bin` を追加

### 3. プロジェクトのセットアップ

```bash
# リポジトリをクローン
git clone <repository-url>
cd contract_ocr

# 仮想環境を作成・有効化
python -m venv .venv
.venv\Scripts\activate

# パッケージをインストール
pip install -r requirements.txt

# マイグレーション実行
python manage.py makemigrations
python manage.py migrate

# 開発サーバー起動
python manage.py runserver
```

### 4. 管理者ユーザーの作成（任意）

```bash
python manage.py createsuperuser
```

## 使い方

1. ブラウザで http://127.0.0.1:8000/ にアクセス
2. 「契約書登録」から PDF または画像ファイルをアップロード
3. 詳細画面で「OCR実行」ボタンをクリック
4. 抽出されたテキストを確認
5. 必要に応じて「編集」ボタンからOCR結果を修正

## 画面一覧

| URL | 画面 |
|-----|------|
| `/` | 契約書一覧 |
| `/contracts/upload/` | 契約書登録 |
| `/contracts/<id>/` | 契約書詳細 |
| `/contracts/<id>/edit/` | OCR結果編集 |
| `/admin/` | 管理画面 |

## ディレクトリ構成

```
contract_ocr/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── project/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── contracts/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── ocr.py
│   ├── urls.py
│   ├── views.py
│   ├── migrations/
│   └── templates/
│       └── contracts/
│           ├── base.html
│           ├── list.html
│           ├── detail.html
│           ├── upload.html
│           ├── edit_ocr.html
│           └── delete_confirm.html
└── media/
    └── contracts/
```

## 技術スタック

- **Backend**: Django 4.2
- **Database**: SQLite3
- **OCR**: Tesseract OCR (pytesseract)
- **PDF処理**: pdf2image, Poppler

## ライセンス

MIT
