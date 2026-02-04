from django.contrib import admin
from .models import Contract


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ['name', 'file_type', 'ocr_status', 'created_at', 'updated_at']
    list_filter = ['file_type', 'ocr_status', 'created_at']
    search_fields = ['name', 'ocr_text']
    readonly_fields = ['created_at', 'updated_at']
