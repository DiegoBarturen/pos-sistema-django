from django.contrib.auth.models import BaseUserManager
from . import constants as user_constants

class UserManager(BaseUserManager):
    def create_user(self, username, email, password=None, **extra_fields):
        email = self.normalize_email(email)
        user = self.model(username=username, email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self.db)
        return user

    def create_superuser(self, username, email, password=None, **extra_fields):
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_active', True)
        extra_fields.setdefault('perfil_id', user_constants.ADMINISTRADOR)
        extra_fields.setdefault('mobile', '000000000')

        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(username, email, password, **extra_fields)

    def update_user(self, data_user):
        iduser = data_user.get('username')
        usuario = self.filter(pk=iduser).update(
            full_name=data_user.get('full_name'),
            email=self.normalize_email(data_user.get('email')),
            perfil_id=data_user.get('perfil_id'),
            mobile=data_user.get('mobile')
        )
        return usuario