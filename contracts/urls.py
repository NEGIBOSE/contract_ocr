"""
contractsアプリのURLルーティングを定義するファイル
各URLパターンと、それに対応するビュー（処理）を紐付けている

"""
from django.urls import path
from . import views

app_name = 'contracts'

"""
path()の引数：
    第1. URLパターン（エンドポイント）
    第2. ビュー（処理や画面を担当する関数/クラス）
    第3. name（このURLパターンの名前。テンプレート等で逆引きに使う）
"""
urlpatterns = [
    path('', views.contract_list, name='list'),
    path('upload/', views.contract_upload, name='upload'),
    path('<int:pk>/', views.contract_detail, name='detail'),
    path('<int:pk>/delete/', views.contract_delete, name='delete'),
    path('<int:pk>/ocr/', views.run_ocr, name='run_ocr'),
    path('<int:pk>/edit/', views.edit_ocr_text, name='edit_ocr'),
]
