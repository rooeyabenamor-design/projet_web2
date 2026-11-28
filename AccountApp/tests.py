from django.contrib.auth.models import Group
from django.test import TestCase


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
