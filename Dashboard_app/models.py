from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Employee(models.Model):
    DESIGNATION_CHOICE=[
        ('Employee','Employee'),
        ('Admin','Admin'),
        ('SuperAdmin','SuperAdmin'),
    ]
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    image=models.ImageField(upload_to='profile_pic',blank=True,null=True)
    designation=models.CharField(max_length=40,choices=DESIGNATION_CHOICE)
    is_approved=models.BooleanField(default=False)


    def __str__(self):
        return self.user.username


class Leave(models.Model):
    STATUS_CHOICES=[
        ('Pending','Pending'),
        ('Approved','Approved'),
        ('Rejected','Rejected'),
    ]
    requested_by = models.CharField(max_length=100,null=True,blank=True) 
    reason = models.TextField()
    from_date = models.DateField()
    to_date = models.DateField()
    is_approved = models.BooleanField(default=False)
    status=models.CharField(max_length=50,choices=STATUS_CHOICES,default='Pending')
    applied_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"- {self.from_date} to {self.to_date}"