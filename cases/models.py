from django.db import models

# Create your models here.
class QueryLog(models.Model):
    case_type = models.CharField(max_length=10)
    case_number = models.CharField(max_length=20)
    filing_year = models.CharField(max_length=4)
    timestamp = models.DateTimeField(auto_now_add=True)
    raw_response = models.TextField()