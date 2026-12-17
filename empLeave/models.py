from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class LeaveRequest(models.Model):
    LEAVE_TYPE_CHOICES=(
        ("Casual","Casual"),
        ("Sick","Sick"),
        ("Annual","Annual"),
        ("Emergency","Emergency")
    )
    STATUS_TYPE_CHOICES=(
        ("Pending","Pending"),
        ("Approved","Approved"),
        ("Rejected","Rejected")
    )

    emp_id=models.ForeignKey(User,on_delete=models.CASCADE)
    
    employee_name=models.CharField(max_length=30)
    leave_type=models.CharField(max_length=30,choices=LEAVE_TYPE_CHOICES)
    reason=models.TextField()
    start_date=models.DateField(auto_now_add=True)
    end_date=models.DateField()
    status=models.CharField(max_length=30,choices=STATUS_TYPE_CHOICES,default="Pending")