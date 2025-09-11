"""
Django models for User
"""

import re
import uuid

from django.contrib.auth.models import (
    AbstractBaseUser,
    BaseUserManager,
    PermissionsMixin,
)
from django.db import models


class UserManager(BaseUserManager):
    """
    User manager Class provides methods for the Class user:
        - validate_password
        - create_user
        - create_employee
        - create_superuser
    """

    def validate_password(self, password, confirm_password):
        """
        Validate password and strength and confirmation
        """
        if password != confirm_password:
            raise ValueError("Passwords do not match!")

        whitespace = r"^(?=.*\s)"
        if re.match(whitespace, password):
            raise ValueError("Password should not contain whitespace!")

        pattern = r"^(?=.*\d)(?=.*[a-z])(?=.*[A-Z])(?=.*[!@#$%^&*()_+])(.{8,20})$"
        if not re.match(pattern, password):
            raise ValueError(
                "Password must be at least 7 characters long, "
                "contain 1 uppercase letter, 1 number, and 1 special character."
            )

    def create_user(
        self,
        national_id=None,
        phone_number=None,
        employee_id=None,
        password=None,
        confirm_password=None,
        role="CITIZEN",
        **extra_fields,
    ):
        """
        User Manager method to create new users
        """
        if not phone_number:
            raise ValueError("Phone Number is required")

        if role == "CITIZEN" and not national_id:
            raise ValueError("National ID is required for citizens")
        if role == "EMPLOYEE" and not employee_id:
            raise ValueError("Employee ID is required for employees")

        if not password:
            raise ValueError("Password is required for user creation")

        # TODO: validate id if exists in national database
        self.validate_password(password, confirm_password)

        user = self.model(
            national_id=national_id,
            employee_id=employee_id,
            phone_number=phone_number,
            role=role,
            **extra_fields,
        )
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_employee(
        self,
        employee_id,
        phone_number,
        password=None,
        confirm_password=None,
        national_id=None,
        **extra_fields,
    ):
        """
        Create an employee (staff) user
        """
        if not employee_id:
            raise ValueError("Employee ID is required for employees")

        extra_fields.setdefault("is_staff", True)
        return self.create_user(
            national_id=national_id,
            employee_id=employee_id,
            phone_number=phone_number,
            password=password,
            confirm_password=confirm_password,
            role="EMPLOYEE",
            **extra_fields,
        )

    def create_superuser(
        self,
        employee_id,
        phone_number,
        password=None,
        confirm_password=None,
        national_id=None,
        **extra_fields,
    ):
        """
        Create a superuser (system admin)
        """
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(
            national_id=national_id,
            employee_id=employee_id,
            phone_number=phone_number,
            password=password,
            confirm_password=confirm_password,
            role="EMPLOYEE",  # superuser -> employee with elevated privileges
            **extra_fields,
        )


class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User class
    """

    ROLE_CHOICES = (("CITIZEN", "Citizen"), ("EMPLOYEE", "Employee"))

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    national_id = models.CharField(max_length=20, unique=True, null=True, blank=True)
    employee_id = models.CharField(max_length=20, unique=True, null=True, blank=True)
    phone_number = models.CharField(max_length=10, unique=True)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default="CITIZEN")
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()
    USERNAME_FIELD = "phone_number"
    REQUIRED_FIELDS = ["national_id"]

    def __str__(self):
        return f"User with role: ({self.role})"
