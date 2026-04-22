from django.http import JsonResponse

from core.api.base import Result


class CustomException(Exception):
    """
    自定义业务异常类
    """

    def __init__(self, msg="业务异常", code="500"):
        self.msg = msg
        self.code = code
        super().__init__(msg)


def global_exception_handler(request, exc):
    """
    全局异常拦截器
    """
    if isinstance(exc, CustomException):
        data = Result.error(msg=exc.msg, code=exc.code)
        return JsonResponse(data=data, status=200, json_dumps_params={"ensure_ascii": False})
    # 系统异常打印日志（可选，方便后台排查真实现场）
    print(f"系统报错了：{exc}")
    data = Result.error(msg="系统内部错误")
    return JsonResponse(data=data, status=200, json_dumps_params={"ensure_ascii": False})
