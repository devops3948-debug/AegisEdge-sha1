from django.db import models

# Create your models here.

import uuid

from django.db import models
from django.utils import timezone


class Node(models.Model):

    class Status(models.TextChoices):
        ONLINE = "online", "Online"
        OFFLINE = "offline", "Offline"
        UNKNOWN = "unknown", "Unknown"
        MAINTENANCE = "maintenance", "Maintenance"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False
    )

    hostname = models.CharField(max_length=255, unique=True)

    ip_address = models.GenericIPAddressField()

    operating_system = models.CharField(
        max_length=100,
        default="Debian"
    )

    os_version = models.CharField(
        max_length=50,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.UNKNOWN
    )

    agent_version = models.CharField(
        max_length=50,
        blank=True
    )

    registered_at = models.DateTimeField(
        auto_now_add=True
    )

    last_seen = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return self.hostname

    def mark_online(self):
        self.status = self.Status.ONLINE
        self.last_seen = timezone.now()
        self.save(update_fields=["status", "last_seen"])
