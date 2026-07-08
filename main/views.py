from django.http import JsonResponse, HttpResponseRedirect
from django.views.decorators.csrf import csrf_exempt
from .models import Contract
import json

@csrf_exempt
def contact(request):
    if request.method == 'POST':
        try:
            if request.content_type and 'json' in request.content_type:
                data = json.loads(request.body)
            else:
                data = request.POST

            contract = Contract.objects.create(
                contact=data.get('contact', ''),
                phone=data.get('phone', ''),
                company=data.get('company', ''),
                project_type=data.get('projectType', ''),
                quantity=data.get('quantity', ''),
                city=data.get('city', ''),
                budget=data.get('budget', ''),
                remark=data.get('remark', ''),
            )

            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'status': 'ok', 'message': '询价已提交，我们会尽快与您联系！', 'id': contract.id})
            else:
                return HttpResponseRedirect('/contact?submitted=1')
        except Exception as e:
            return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
    return JsonResponse({'status': 'error', 'message': '仅支持 POST'}, status=405)
