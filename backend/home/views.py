from django.http import JsonResponse
from .models import TrendData, AiToolTrend, FrameworkTrend, DatabaseTrend
from dbti.models import DbtiTestResult
from recommendations.models import RecommendedProject


def home_stats(request):
    data = {
        "test_count": DbtiTestResult.objects.count(),
        "recommended_project_count": RecommendedProject.objects.count(),
    }

    return JsonResponse(data, json_dumps_params={'ensure_ascii': False})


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
        "source": t.source,  
        "year": t.year
    } for t in trends]
    
    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})


def ai_tool_trend_list(request):
    target_year = request.GET.get('year', 2025)
    try:
        limit = int(request.GET.get('limit', 10))
    except ValueError:
        limit = 10

    trends = AiToolTrend.objects.filter(year=target_year)[:limit]

    data = [{
        "id": t.id,
        "rank": t.rank,
        "name": t.tool_name,
        "usage_rate": t.usage_percent,
        "source": t.source,
        "year": t.year
    } for t in trends]

    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})


def framework_trend_list(request):
    target_year = request.GET.get('year', 2025)
    try:
        limit = int(request.GET.get('limit', 10))
    except ValueError:
        limit = 10

    trends = FrameworkTrend.objects.filter(year=target_year)[:limit]

    data = [{
        "id": t.id,
        "rank": t.rank,
        "name": t.framework_name,
        "usage_rate": t.usage_percent,
        "source": t.source,
        "year": t.year
    } for t in trends]

    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})


def database_trend_list(request):
    target_year = request.GET.get('year', 2025)
    try:
        limit = int(request.GET.get('limit', 10))
    except ValueError:
        limit = 10

    trends = DatabaseTrend.objects.filter(year=target_year)[:limit]

    data = [{
        "id": t.id,
        "rank": t.rank,
        "name": t.database_name,
        "usage_rate": t.usage_percent,
        "source": t.source,
        "year": t.year
    } for t in trends]

    return JsonResponse(data, safe=False, json_dumps_params={'ensure_ascii': False})
