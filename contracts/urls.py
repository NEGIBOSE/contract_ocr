from django.urls import path
from . import views

app_name = 'contracts'

urlpatterns = [
    path('', views.contract_list, name='list'),
    path('upload/', views.contract_upload, name='upload'),
    path('<int:pk>/', views.contract_detail, name='detail'),
    path('<int:pk>/delete/', views.contract_delete, name='delete'),
    path('<int:pk>/ocr/', views.run_ocr, name='run_ocr'),
    path('<int:pk>/edit/', views.edit_ocr_text, name='edit_ocr'),
]
