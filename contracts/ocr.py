"""OCR処理モジュール"""
import os
import pytesseract
from PIL import Image
from pdf2image import convert_from_path
from django.conf import settings

# Tesseractのパスを設定
pytesseract.pytesseract.tesseract_cmd = settings.TESSERACT_CMD


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    PDFファイルからテキストを抽出する

    Args:
        pdf_path: PDFファイルのパス

    Returns:
        抽出されたテキスト
    """
    try:
        # PDFを画像に変換
        images = convert_from_path(pdf_path)

        # 各ページからテキストを抽出
        text_parts = []
        for i, image in enumerate(images, 1):
            page_text = pytesseract.image_to_string(image, lang='jpn')
            text_parts.append(f"--- ページ {i} ---\n{page_text}")

        return '\n\n'.join(text_parts)

    except Exception as e:
        raise RuntimeError(f'OCR処理に失敗しました: {str(e)}')


def extract_text_from_image(image_path: str) -> str:
    """
    画像ファイルからテキストを抽出する（MPO形式対応）

    Args:
        image_path: 画像ファイルのパス

    Returns:
        抽出されたテキスト
    """
    try:
        # ファイルが存在するか確認
        if not os.path.exists(image_path):
            raise FileNotFoundError(f'ファイルが見つかりません: {image_path}')
        
        # 画像を開く
        image = Image.open(image_path)
        
        # MPO形式（複数画像）の場合、最初の画像を使用
        if hasattr(image, 'n_frames'):
            # 複数フレーム画像の場合、最初のフレームに移動
            image.seek(0)
        
        # RGB モードに変換（RGBA や他のモードに対応）
        if image.mode != 'RGB':
            image = image.convert('RGB')
        
        text = pytesseract.image_to_string(image, lang='jpn')
        return text

    except FileNotFoundError as e:
        raise RuntimeError(f'ファイルエラー: {str(e)}')
    except Exception as e:
        raise RuntimeError(f'OCR処理に失敗しました: {str(e)}')


def extract_text(file_path: str) -> str:
    """
    ファイルからテキストを抽出する（PDF/画像自動判定）

    Args:
        file_path: ファイルのパス

    Returns:
        抽出されたテキスト
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == '.pdf':
        return extract_text_from_pdf(file_path)
    elif ext in ['.png', '.jpg', '.jpeg']:
        return extract_text_from_image(file_path)
    else:
        raise ValueError(f'未対応のファイル形式です: {ext}')
