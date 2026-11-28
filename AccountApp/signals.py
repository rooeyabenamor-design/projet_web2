from django.contrib.auth.models import Group, Permission
from django.db.models import Q
from django.db.models.signals import post_migrate
from django.dispatch import receiver


@receiver(post_migrate, dispatch_uid='AccountApp.create_secretaries_group')
def create_secretaries_group(sender, **kwargs):
    if sender.label != 'AppointmentApp':
        return

    appointment_permissions = ('add_appointment', 'change_appointment', 'view_appointment')
    catalog_permissions = ('view_doctor', 'view_patient', 'view_specialty')
    permissions = Permission.objects.filter(
        Q(
            content_type__app_label='AppointmentApp',
            codename__in=appointment_permissions,
        )
        | Q(
            content_type__app_label='AccountApp',
            codename__in=catalog_permissions,
        )
    )
    required_permissions = {
        ('AppointmentApp', codename) for codename in appointment_permissions
    } | {
        ('AccountApp', codename) for codename in catalog_permissions
    }
    found_permissions = {
        (permission.content_type.app_label, permission.codename)
        for permission in permissions
    }
    missing_permissions = required_permissions - found_permissions
    if missing_permissions:
        raise RuntimeError(
            f"Permissions required for the Secrétaires group are missing: "
            f"{sorted(missing_permissions)}"
        )

    group, created = Group.objects.get_or_create(name='Secrétaires')
    if created:
        group.permissions.set(permissions)
