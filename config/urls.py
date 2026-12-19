from django.contrib import admin
from django.urls import include, path
from django.views.generic import TemplateView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("quiz.urls")),
    # The React single-page app is served at the root.
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
]
