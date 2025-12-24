from django.urls import path
from .views import *

urlpatterns = [
    path('', Home.as_view(), name="home"),
    path('signup/', SignUp.as_view(), name="signup"),
    path('signin/', SignIn.as_view(), name="signin"),
    path('signout/', SignOut.as_view(), name="signout"),
    path('categories/<int:pk>/', Category.as_view(), name="category"),
    path('articles/<int:pk>/', detail, name="detail"),
    path('comments/<int:pk>/', add_comment, name="comment"),
    path('search/', Search.as_view(), name="search"),
]