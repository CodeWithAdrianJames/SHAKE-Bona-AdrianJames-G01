from django.urls import path

from .views import (
    AdminDashboardView,
    DashboardRedirectView,
    EncoderDashboardView,
    LandingView,
)

urlpatterns = [
    # Public landing page for signed-out visitors; signed-in users are redirected to their dashboard.
    path("", LandingView.as_view(), name="dashboard"),
    path("dashboard/", DashboardRedirectView.as_view(), name="dashboard_root"),
    path("dashboard/admin/", AdminDashboardView.as_view(), name="admin_dashboard"),
    path("dashboard/encoder/", EncoderDashboardView.as_view(), name="encoder_dashboard"),
]
