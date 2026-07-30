from django.contrib import admin

from .models import MessageTemplate, SubscriptionPlan

admin.site.register(SubscriptionPlan)
admin.site.register(MessageTemplate)
