from django.contrib.auth import get_user_model
from django.db.models.signals import pre_save
from django.dispatch import receiver

User = get_user_model()

@receiver(pre_save, sender=User)
def enforce_role_rules(sender, instance: User, **kwargs):
    # Employees cannot deactivate admins or higher roles
    if not instance.pk:
        return
    try:
        existing = User.objects.get(pk=instance.pk)
    except User.DoesNotExist:
        return
    protected_roles = {'admin', 'manager'}
    if existing.role in protected_roles:
        # prevent lowering role or deactivating
        instance.is_active = True
        instance.role = existing.role
