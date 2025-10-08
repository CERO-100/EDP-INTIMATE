# myapp/models.py
from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    department = models.CharField(max_length=100)
    designation = models.CharField(max_length=100)

    def __str__(self):
        return self.user.username

class Product(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    amc_details = models.TextField(blank=True)

    def __str__(self):
        return self.name

class Manual(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    file = models.FileField(upload_to='manuals/')

    def __str__(self):
        return f"Manual for {self.product.name}"

class Issue(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Assigned', 'Assigned'),
        ('Resolved', 'Resolved')
    ]
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    description = models.TextField()
    assigned_to = models.ForeignKey(Employee, null=True, blank=True, on_delete=models.SET_NULL)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Issue by {self.customer.username} - {self.status}"

class SupportRequest(models.Model):
    issue = models.ForeignKey(Issue, on_delete=models.CASCADE)
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    response = models.TextField()
    resolved = models.BooleanField(default=False)

    def __str__(self):
        return f"Support for Issue {self.issue.id}"
