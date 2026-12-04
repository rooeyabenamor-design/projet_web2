from django.contrib.auth.models import Group
from django.test import TestCase
from django.urls import reverse

from .models import Doctor, Patient, Specialty


class SecretariesGroupTests(TestCase):
    def test_group_has_limited_appointment_and_read_only_catalog_permissions(self):
        group = Group.objects.get(name='Secrétaires')
        permissions = set(
            group.permissions.values_list('content_type__app_label', 'codename')
        )

        self.assertSetEqual(
            permissions,
            {
                ('AppointmentApp', 'add_appointment'),
                ('AppointmentApp', 'change_appointment'),
                ('AppointmentApp', 'view_appointment'),
                ('AccountApp', 'view_doctor'),
                ('AccountApp', 'view_patient'),
                ('AccountApp', 'view_specialty'),
            },
        )


class AccountAdminModelNamesTests(TestCase):
    def test_account_models_have_distinct_admin_labels(self):
        self.assertEqual(Doctor._meta.verbose_name_plural, "doctors")
        self.assertEqual(Patient._meta.verbose_name_plural, "patients")
        self.assertEqual(Specialty._meta.verbose_name_plural, "specialties")


class AccountViewsTests(TestCase):
    def test_home_view_displays_the_name_from_the_url(self):
        response = self.client.get(reverse('homePage', kwargs={'name': 'Ichrak'}))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello Ichrak!!')

    def test_specialties_view_lists_specialties_and_associated_doctors(self):
        specialty = Specialty.objects.create(name='Cardiology')
        doctor = Doctor.objects.create_user(
            username='doctor',
            password='test-password',
            first_name='Sam',
            last_name='Doctor',
            license_number='123456',
            phone='12345678',
        )
        doctor.specialties.add(specialty)

        response = self.client.get(reverse('listSpecialities'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Cardiology')
        self.assertContains(response, 'Sam Doctor')
