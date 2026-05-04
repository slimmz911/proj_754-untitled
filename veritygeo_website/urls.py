"""
URL configuration for veritygeo_website project.
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("services/", include("services.urls")),
    path("projects/", include("projects.urls")),
    path("clients/", include("clients.urls")),
    path("contact/", include("contact.urls")),
]
