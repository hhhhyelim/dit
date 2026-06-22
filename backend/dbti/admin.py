from django.contrib import admin
from .models import DbtiType, DbtiCompatibility, DbtiQuestion, DbtiOption, DbtiTestResult

admin.site.register(DbtiType)
admin.site.register(DbtiCompatibility)
admin.site.register(DbtiQuestion)
admin.site.register(DbtiOption)
admin.site.register(DbtiTestResult)