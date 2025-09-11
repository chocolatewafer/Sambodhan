"""
User Backend (Custom)
"""

from django.contrib.auth.backends import BaseBackend
from django.db.models import Q
from .models import User


class UserBackend(BaseBackend):
    """
    Custom authentication backend to allow login with:
      - national_id (for citizens)
      - employee_id (for employees)
      - phone_number (for both)
    """

    def authenticate(self, request, username=None, password=None, **kwargs):
        if username is None or password is None:
            return None

        try:
            # Try to find user by any of the allowed identifiers
            user = User.objects.filter(
                Q(national_id=username)
                | Q(employee_id=username)
                | Q(phone_number=username)
            ).first()

            if user and user.check_password(password):
                return user
        except User.DoesNotExist:
            return None
        return None

    def get_user(self, user_id):
        try:
            return User.objects.get(pk=user_id)
        except User.DoesNotExist:
            return None
