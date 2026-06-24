from django.contrib import admin
from django.urls import path, include
from home.views import tech_stack_trend_list, home_stats, ai_tool_trend_list, framework_trend_list, database_trend_list # 🎯 home 앱의 뷰 함수 임포트
from dbti.views import DbtiUserResultsListView

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/accounts/', include('accounts.urls')),
    path('api/v1/mypage/', include('accounts.mypage_urls')),
    path('api/v1/trends/tech-stacks/', tech_stack_trend_list, name='tech-stack-trends'),
    path('api/v1/trends/ai-tools/', ai_tool_trend_list, name='ai-tool-trends'),
    path('api/v1/trends/frameworks/', framework_trend_list, name='framework-trends'),
    path('api/v1/trends/databases/', database_trend_list, name='database-trends'),
    path('api/v1/home/stats/', home_stats, name='home-stats'),
    path('api/v1/dbti/', include('dbti.urls')),
    path('api/v1/community/', include('community.urls')),
    path('api/v1/mypage/dbti-results/', DbtiUserResultsListView.as_view(), name='mypage-dbti-results'),
    path('api/v1/recommendations/', include('recommendations.urls')),
    path('api/v1/projects/', include('projects.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
