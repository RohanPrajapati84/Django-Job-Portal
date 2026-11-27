from django.db import models
from django.contrib.auth.models import User

class User(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Job(models.Model):
    title=models.CharField(max_length=200)
    company=models.CharField(max_length=200)
    location=models.CharField(max_length=100)
    salary=models.CharField(max_length=50)
    description=models.TextField()
    created_by = models.ForeignKey(
    User,
    on_delete=models.CASCADE,
    null=True,
    blank=True,
    related_name="posted_jobs")

    def __str__(self):
        return self.title

class Application(models.Model):
    STATUS=[
        ("Pending","Pending"),
        ("Accepted","Accepted"),
        ("Rejected","Rejected"),
            ]
    job=models.ForeignKey(Job, on_delete=models.CASCADE)
    applicant=models.ForeignKey(User, on_delete=models.CASCADE)
    applied_at=models.DateTimeField(auto_now_add=True)
    status=models.CharField(max_length=20,choices=STATUS,default="Pending")

    def __str__(self):
        return f"{self.applicant.name} - {self.job.title}"


