import os
from django import forms
from .models import Contract

ALLOWED_EXTENSIONS = [
    '.pdf',
    '.png',
    '.jpg',
    '.jpeg',
]


class ContractUploadForm(forms.ModelForm):
    """契約書アップロードフォーム"""

    class Meta:
        model = Contract
        fields = ['name', 'file']
        widgets = {
            'name': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': '契約書名を入力'
            }),
            'file': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': (
                    'application/pdf,'
                    'image/png,'
                    'image/jpeg,'
                    '.pdf,'
                    '.png,'
                    '.jpg,'
                    '.jpeg'
                )
            }),
        }

    def clean_file(self):
        file = self.cleaned_data.get('file')
        if file:
            ext = os.path.splitext(file.name)[1].lower()
            if ext not in ALLOWED_EXTENSIONS:
                raise forms.ValidationError('対応形式: PDF, PNG, JPG')
            if file.size > 10 * 1024 * 1024:  # 10MB
                raise forms.ValidationError('ファイルサイズは10MB以下にしてください。')
        return file


class OcrTextEditForm(forms.ModelForm):
    """OCR結果編集フォーム"""

    class Meta:
        model = Contract
        fields = ['ocr_text']
        widgets = {
            'ocr_text': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 20,
            }),
        }
