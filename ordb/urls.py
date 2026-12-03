"""ordb 项目路由：首页 + Admin。各模块检索页在第 2 周逐步添加。"""
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
]
