from django.urls import path
from core.views import*


urlpatterns = [
    path('', home, name = "homepage"),
    path('login/', user_login, name = "login"),
    path('register/', user_register, name = "register")

]