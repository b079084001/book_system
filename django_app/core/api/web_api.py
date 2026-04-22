from typing import Optional

from ninja import Router, Schema
from core.api.base import Result
from core.exceptions import CustomException
from core.models import Admin

# 创建的是路由对象
router = Router()


# 定义输入模型
class UserIn(Schema):
    username: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None
    newPassword: Optional[str] = None


@router.get("/")
def index(request):
    """默认请求路由"""
    return Result.success()


@router.post("/login")
def login(request, user_in: UserIn):
    """登录接口"""
    if user_in.role == '管理员':
        admin = Admin.objects.filter(username=user_in.username).first()
        if not admin or (user_in.password != admin.password):
            return Result.error(msg="账号或密码错误")
        return Result.success(admin)
    return Result.error(msg="角色权限错误")


@router.post("/register")
def register(request):
    """注册接口"""
    return Result.success()


@router.put("/updatePassword")
def update_password(request, user_in: UserIn):
    """修改密码接口"""
    if user_in.role == '管理员':
        admin = Admin.objects.filter(username=user_in.username).first()
        if not admin:
            raise CustomException(msg="用户不存在")
        if user_in.password != admin.password:
            raise CustomException(msg="原密码错误")
        admin.password = user_in.newPassword  #
        admin.save()
        return Result.success()
    return Result.error(msg="角色权限错误")
