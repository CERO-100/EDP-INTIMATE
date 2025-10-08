from django.contrib import admin
from .models import Employee, Product, Manual, Issue, SupportRequest

admin.site.register(Employee)
admin.site.register(Product)
admin.site.register(Manual)
admin.site.register(Issue)
admin.site.register(SupportRequest)
