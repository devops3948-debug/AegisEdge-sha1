from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Node


@admin.register(Node)
class NodeAdmin(admin.ModelAdmin):

    list_display = (
        "hostname",
        "ip_address",
        "operating_system",
        "status",
        "last_seen",
    )

    list_filter = (
        "status",
        "operating_system",
    )

    search_fields = (
        "hostname",
        "ip_address",
    )

    readonly_fields = (
        "id",
        "registered_at",
        "last_seen",
    )
