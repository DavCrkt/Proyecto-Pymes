from django.contrib import admin
from .models import Cliente, Auditoria


class ClienteAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'email', 'telefono', 'fecha_creacion', 'creado_por')
    exclude = ('creado_por',)

    def save_model(self, request, obj, form, change):
        if not change:
            obj.creado_por = request.user
        super().save_model(request, obj, form, change)


class AuditoriaAdmin(admin.ModelAdmin):
    list_display = ('usuario', 'accion', 'modelo', 'objeto_id', 'fecha')
    readonly_fields = ('usuario', 'accion', 'modelo', 'objeto_id', 'fecha')

    def has_add_permission(self, request):
        return False

    def has_delete_permission(self, request, obj=None):
        return False


admin.site.register(Cliente, ClienteAdmin)
admin.site.register(Auditoria, AuditoriaAdmin)

