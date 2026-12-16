from django.shortcuts import render

# Create your views here.


from django.shortcuts import render
from infrastructure.models import Node


def dashboard_home(request):

    nodes = Node.objects.all().order_by("-registered_at")

    context = {
        "total_nodes": nodes.count(),
        "online_nodes": nodes.filter(
            status=Node.Status.ONLINE
        ).count(),
        "offline_nodes": nodes.filter(
            status=Node.Status.OFFLINE
        ).count(),
        "unknown_nodes": nodes.filter(
            status=Node.Status.UNKNOWN
        ).count(),
        "nodes": nodes[:10],
    }

    return render(
        request,
        "dashboard/index.html",
        context
    )
