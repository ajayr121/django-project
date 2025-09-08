from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.register_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("home/", views.home_view, name="home"),
    path("add_more_details/",views.add_more_details_view ,name = "add_more_details" ),
    path("show_profile/", views.show_profile_view , name = "show_profile"),


]
