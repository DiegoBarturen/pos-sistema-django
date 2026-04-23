from django.contrib import admin
from .models import Usuario, Perfil, DispositivoMovil, UbicacionDispositivo

admin.site.register(Usuario)
admin.site.register(Perfil)
admin.site.register(DispositivoMovil)
admin.site.register(UbicacionDispositivo)
