from django.urls import path

from . import views

urlpatterns = [
    path('', views.profile_page, name='profile'),
    path('post/', views.create_post, name='create_post'),
    path('post/<int:post_id>/like/', views.like_post, name='like_post'),
    path('post/<int:post_id>/comment/', views.add_comment, name='add_comment'),
]