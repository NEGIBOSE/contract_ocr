from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST

from .models import Contract
from .forms import ContractUploadForm, OcrTextEditForm
from .ocr import extract_text


def contract_list(request):
    """契約書一覧画面"""
    contracts = Contract.objects.all()
    return render(request, 'contracts/list.html', {'contracts': contracts})


def contract_detail(request, pk):
    """契約書詳細画面"""
    contract = get_object_or_404(Contract, pk=pk)
    return render(request, 'contracts/detail.html', {'contract': contract})


def contract_upload(request):
    """契約書登録画面"""
    if request.method == 'POST':
        form = ContractUploadForm(request.POST, request.FILES)
        if form.is_valid():
            contract = form.save()
            messages.success(request, f'「{contract.name}」を登録しました。')
            return redirect('contracts:detail', pk=contract.pk)
    else:
        form = ContractUploadForm()
    return render(request, 'contracts/upload.html', {'form': form})


def contract_delete(request, pk):
    """契約書削除"""
    contract = get_object_or_404(Contract, pk=pk)
    if request.method == 'POST':
        name = contract.name
        # ファイルも削除
        if contract.file:
            contract.file.delete(save=False)
        contract.delete()
        messages.success(request, f'「{name}」を削除しました。')
        return redirect('contracts:list')
    return render(request, 'contracts/delete_confirm.html', {'contract': contract})


@require_POST
def run_ocr(request, pk):
    """OCR処理を実行"""
    contract = get_object_or_404(Contract, pk=pk)

    if contract.ocr_status == Contract.OcrStatus.PROCESSING:
        return JsonResponse({'error': 'OCR処理中です'}, status=400)

    try:
        # 処理中に更新
        contract.ocr_status = Contract.OcrStatus.PROCESSING
        contract.save()

        # OCR実行
        file_path = contract.file.path
        ocr_text = extract_text(file_path)

        # 結果を保存
        contract.ocr_text = ocr_text
        contract.ocr_status = Contract.OcrStatus.COMPLETED
        contract.save()

        messages.success(request, 'OCR処理が完了しました。')
        return JsonResponse({'success': True, 'redirect': f'/contracts/{pk}/'})

    except Exception as e:
        contract.ocr_status = Contract.OcrStatus.FAILED
        contract.save()
        return JsonResponse({'error': str(e)}, status=500)


def edit_ocr_text(request, pk):
    """OCR結果編集画面"""
    contract = get_object_or_404(Contract, pk=pk)

    if request.method == 'POST':
        form = OcrTextEditForm(request.POST, instance=contract)
        if form.is_valid():
            form.save()
            messages.success(request, 'OCR結果を保存しました。')
            return redirect('contracts:detail', pk=pk)
    else:
        form = OcrTextEditForm(instance=contract)

    return render(request, 'contracts/edit_ocr.html', {
        'contract': contract,
        'form': form,
    })
