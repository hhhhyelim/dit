from django.http import JsonResponse
from .models import TrendData 

def tech_stack_trend_list(request):
    target_year = request.GET.get('year', 2025)
    try:
        limit = int(request.GET.get('limit', 10))
    except ValueError:
        limit = 10

    trends = TrendData.objects.filter(year=target_year)[:limit]
    
    data = [{
        "id": t.id,
        "rank": t.rank,
        "name": t.language,          
        "usage_rate": t.usage_percent, 
        "source": "Stack Overflow",  
        "year": t.year
    } for t in trends]
    
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})