from django.test import TestCase
from django.contrib.auth import get_user_model, authenticate

User = get_user_model()


class UserModelTests(TestCase):
    """
    test
    """

    def test_create_citizen_user(self):
        """Citizen user should be created successfully"""
        user = User.objects.create_user(
            national_id="CIT123",
            phone_number="9876543210",
            password="StrongPass@1",
            confirm_password="StrongPass@1",
        )
        self.assertEqual(user.national_id, "CIT123")
        self.assertEqual(user.phone_number, "9876543210")
        self.assertTrue(user.check_password("StrongPass@1"))
        self.assertEqual(user.role, "CITIZEN")
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)

    def test_create_employee_user(self):
        """Employee user should be created with employee_id"""
        emp = User.objects.create_employee(
            employee_id="EMP001",
            phone_number="9123456789",
            password="StrongPass@2",
            confirm_password="StrongPass@2",
        )
        self.assertEqual(emp.employee_id, "EMP001")
        self.assertTrue(emp.is_staff)
        self.assertFalse(emp.is_superuser)
        self.assertEqual(emp.role, "EMPLOYEE")

    def test_create_superuser(self):
        """Superuser should have elevated privileges"""
        admin = User.objects.create_superuser(
            employee_id="ADMIN001",
            phone_number="9000000000",
            password="StrongPass@3",
            confirm_password="StrongPass@3",
        )
        self.assertTrue(admin.is_staff)
        self.assertTrue(admin.is_superuser)
        self.assertEqual(admin.role, "EMPLOYEE")

    def test_password_mismatch_raises_error(self):
        """Creating user with mismatched passwords should raise error"""
        with self.assertRaises(ValueError):
            User.objects.create_user(
                national_id="CIT999",
                phone_number="9111111111",
                password="Mismatch@123",
                confirm_password="Different@123",
            )

    def test_missing_phone_number_raises_error(self):
        """Creating user without phone_number should raise error"""
        with self.assertRaises(ValueError):
            User.objects.create_user(
                national_id="CIT888",
                phone_number=None,
                password="ValidPass@1",
                confirm_password="ValidPass@1",
            )

    # --------------------
    # Authentication tests
    # --------------------

    def setUp(self):
        """Create sample users for authentication tests"""
        self.citizen = User.objects.create_user(
            national_id="CIT777",
            phone_number="9991112222",
            password="Citizen@123",
            confirm_password="Citizen@123",
        )
        self.employee = User.objects.create_employee(
            employee_id="EMP777",
            phone_number="8881112222",
            password="Employee@123",
            confirm_password="Employee@123",
        )

    def test_authenticate_with_national_id(self):
        """Citizen should login with national_id"""
        user = authenticate(username="CIT777", password="Citizen@123")
        self.assertIsNotNone(user)
        self.assertEqual(user.national_id, "CIT777")

    def test_authenticate_with_employee_id(self):
        """Employee should login with employee_id"""
        user = authenticate(username="EMP777", password="Employee@123")
        self.assertIsNotNone(user)
        self.assertEqual(user.employee_id, "EMP777")

    def test_authenticate_with_phone_number(self):
        """Both users should login with phone_number"""
        user1 = authenticate(username="9991112222", password="Citizen@123")
        user2 = authenticate(username="8881112222", password="Employee@123")
        self.assertEqual(user1.national_id, "CIT777")
        self.assertEqual(user2.employee_id, "EMP777")

    def test_authenticate_wrong_password_fails(self):
        """Login should fail with incorrect password"""
        user = authenticate(username="CIT777", password="WrongPass@123")
        self.assertIsNone(user)

    def test_authenticate_nonexistent_user_fails(self):
        """Login should fail if user does not exist"""
        user = authenticate(username="FAKE123", password="Whatever@1")
        self.assertIsNone(user)
