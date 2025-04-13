from django.contrib.auth.models import User
from django.db import models
from django.utils.timezone import now

class SubscriptionPlan(models.Model):
    name = models.CharField(max_length=50)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    duration = models.IntegerField(help_text="Duration in days")
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class UserSubscription(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    plan = models.ForeignKey(SubscriptionPlan, on_delete=models.SET_NULL, null=True)
    start_date = models.DateTimeField(default=now)
    end_date = models.DateTimeField()
    canceled = models.BooleanField(default=False)  # Track if subscription is canceled

    def is_active(self):
        return not self.canceled and self.end_date > now()