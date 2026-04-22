from typing import Optional, Any

from django.db.models import QuerySet, Model
from django.forms import model_to_dict
from ninja import Schema


class Result(Schema):
    code: str = "200"
    msg: str = "请求成功"
    data: Optional[Any] = None

    @staticmethod
    def success(data: Any = None, msg: str = "请求成功"):
        """成功返回的快捷方法"""

        # 处理任意对象的内部函数
        def serialize(obj):
            # 1. 处理 Django 查询集
            if isinstance(obj, QuerySet):
                return [serialize(item) for item in obj]
            # 2. 处理 Django 模型实例
            if isinstance(obj, Model):
                return model_to_dict(obj)
            # 3. 处理列表或元组
            if isinstance(obj, (list, tuple)):
                return [serialize(item) for item in obj]
            # 4. 处理字典
            if isinstance(obj, dict):
                return {k: serialize(v) for k, v in obj.items()}
            # 5. 处理普通对象
            if hasattr(obj, "__dict__"):
                return {k: serialize(v) for k, v in obj.__dict__.items() if not k.startswith('_')}
            # 6. 基本类型直接返回
            return obj

        data = serialize(data)
        return {"code": "200", "msg": msg, "data": data}

    @staticmethod
    def error(msg: str = "请求失败", code: str = "500", data: Any = None):
        """失败返回的快捷方法"""
        return {"code": code, "msg": msg, "data": data}