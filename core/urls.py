from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from . import views, dashboard
from .forms import OwnerLoginForm

urlpatterns = [
    path("", views.home, name="home"),
    path("login/", LoginView.as_view(template_name="core/login.html",
                                     authentication_form=OwnerLoginForm), name="login"),
    path("logout/", LogoutView.as_view(next_page="/"), name="logout"),
    path("dashboard/", dashboard.home, name="dash_home"),
    path("dashboard/profile/", dashboard.profile, name="dash_profile"),
    path("dashboard/<str:key>/", dashboard.item_list, name="dash_list"),
    path("dashboard/<str:key>/add/", dashboard.item_edit, name="dash_add"),
    path("dashboard/<str:key>/<int:pk>/edit/", dashboard.item_edit, name="dash_edit"),
    path("dashboard/<str:key>/<int:pk>/delete/", dashboard.item_delete, name="dash_delete"),
]