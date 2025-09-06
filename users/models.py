import uuid

from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin
from django.db import models


class User(AbstractBaseUser, PermissionsMixin):

    ROLE_CHOICES = (("CITIZEN", "Citizen"), ("EMPLOYEE", "Employee"))

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    national_id = models.CharField(max_length=20, unique=True)
    phone_number = models.CharField(max_length=10, unique=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="CITIZEN")
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)

    # objects = UserManager()
    USERNAME_FIELD = "national_id"
    REQUIRED_FIELDS = ["phone_number"]

    def __str__(self):
        return f"User with role: ({self.role})"
