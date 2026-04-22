from django.urls import path
from core.api import api

urlpatterns = [
    path("",api.urls) #全局配置，所有请求交给 Ninja 处理
]