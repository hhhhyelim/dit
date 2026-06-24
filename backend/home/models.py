from django.db import models

class TrendData(models.Model):
    year = models.IntegerField()
    rank = models.IntegerField()
    language = models.CharField(max_length=50)
    usage_percent = models.FloatField()
    source = models.CharField(max_length=100)

    class Meta:
        ordering = ['rank']


class AiToolTrend(models.Model):
    year = models.IntegerField()
    rank = models.IntegerField()
    tool_name = models.CharField(max_length=50)
    usage_percent = models.FloatField()
    source = models.CharField(max_length=100)

    class Meta:
        ordering = ['rank']


class FrameworkTrend(models.Model):
    year = models.IntegerField()
    rank = models.IntegerField()
    framework_name = models.CharField(max_length=50)
    usage_percent = models.FloatField()
    source = models.CharField(max_length=100)

    class Meta:
        ordering = ['rank']


class DatabaseTrend(models.Model):
    year = models.IntegerField()
    rank = models.IntegerField()
    database_name = models.CharField(max_length=50)
    usage_percent = models.FloatField()
    source = models.CharField(max_length=100)

    class Meta:
        ordering = ['rank']