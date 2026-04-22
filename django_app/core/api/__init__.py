# core/api/__init__.py

import json
from ninja import NinjaAPI
from ninja.renderers import JSONRenderer
from django.http import HttpResponse
from core.exceptions import global_exception_handler

# 这里注册各个模块的路由
from .web_api import router as web_router
from .admin_api import router as admin_router
from .files_api import router as files_router

# 自定义JSON渲染器，保证中文正常显示
class MyJSONRenderer(JSONRenderer):
    def render(self, request, data, *, response_status):
        # ensure_ascii=False 是显示中文的关键
        return json.dumps(data, ensure_ascii=False, indent=2)

# 初始化API实例
api = NinjaAPI(
    title="管理系统后台管理接口",
    version="1.0.0",
    description="基于Django Ninja + Vue3的全栈脚手架接口文档。",
    docs_url="/docs",
    renderer=MyJSONRenderer()
)

# 统一异常处理
api.add_exception_handler(Exception, global_exception_handler)

# 注册路由
api.add_router("/", web_router, tags=["web接口"])
api.add_router("/admin", admin_router, tags=["管理员模块"])
api.add_router("/files", files_router, tags=["文件模块"])