from django.contrib import admin
from django.urls import path, include
from home.views import tech_stack_trend_list # 🎯 home 앱의 뷰 함수 임포트


urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/v1/accounts/', include('accounts.urls')),
    path('api/v1/trends/tech-stacks/', tech_stack_trend_list, name='tech-stack-trends'),
    path('api/v1/dbti/', include('dbti.urls')),
    path('api/v1/community/', include('community.urls')),
]
