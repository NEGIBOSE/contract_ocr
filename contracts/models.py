import os
from django.db import models


class Contract(models.Model):
    """契約書モデル"""

    class OcrStatus(models.TextChoices):
        PENDING = 'pending', 'OCR未実行'
        PROCESSING = 'processing', 'OCR処理中'
        COMPLETED = 'completed', 'OCR完了'
        FAILED = 'failed', 'OCR失敗'

    class FileType(models.TextChoices):
        PDF = 'pdf', 'PDF'
        IMAGE = 'image', '画像'

    name = models.CharField('契約書名', max_length=255)
    file = models.FileField('ファイル', upload_to='contracts/')
    file_type = models.CharField(
        'ファイル種別',
        max_length=10,
        choices=FileType.choices,
        default=FileType.PDF
    )
    ocr_text = models.TextField('OCR結果', blank=True, default='')
    ocr_status = models.CharField(
        'OCR処理状態',
        max_length=20,
        choices=OcrStatus.choices,
        default=OcrStatus.PENDING
    )
    created_at = models.DateTimeField('登録日時', auto_now_add=True)
    updated_at = models.DateTimeField('更新日時', auto_now=True)

    class Meta:
        verbose_name = '契約書'
        verbose_name_plural = '契約書'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        # ファイル拡張子からファイルタイプを自動判定
        if self.file:
            ext = os.path.splitext(self.file.name)[1].lower()
            if ext == '.pdf':
                self.file_type = self.FileType.PDF
            elif ext in ['.png', '.jpg', '.jpeg', '.gif', '.bmp', '.tiff', '.tif']:
                self.file_type = self.FileType.IMAGE
        super().save(*args, **kwargs)

    @property
    def is_pdf(self):
        return self.file_type == self.FileType.PDF

    @property
    def is_image(self):
        return self.file_type == self.FileType.IMAGE
