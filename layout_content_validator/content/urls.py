from django.urls import path
from .views import LayoutContentAPIView

urlpatterns = [
    path("layouts/", LayoutContentAPIView.as_view(), name="layout-content"),
]
