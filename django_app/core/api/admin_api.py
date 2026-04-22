from typing import List

from django.core.paginator import Paginator
from ninja import Router, ModelSchema

from core.api.base import Result
from core.exceptions import CustomException
from core.models import Admin

# 创建的是路由对象
router = Router()


# 定义前端发送过来的数据结构
class DataIn(ModelSchema):
    class Meta:
        model = Admin
        fields = '__all__'
        fields_optional = '__all__'


# ---API接口---

@router.post("/add", response=Result)
def add(request, data: DataIn):
    """新增数据"""
    admin_data = Admin.objects.filter(username=data.username).first()
    if admin_data:
        raise CustomException(msg="账号已存在")
    if not data.password:
        data.password = 'admin'  # 设置默认密码
    data.role = '管理员'
    Admin.objects.create(**data.dict(exclude={"id"}))
    return Result.success()


@router.put("/update", response=Result)
def update(request, data: DataIn):
    """更新数据"""
    if not data.id:
        raise CustomException("ID不能为空")
    update_dict = data.dict(exclude_unset=True)
    Admin.objects.filter(id=data.id).update(**update_dict)
    return Result.success()


@router.delete("/delete/{admin_id}", response=Result)
def delete(request, admin_id: int):
    """删除管理员"""
    Admin.objects.filter(id=admin_id).delete()
    return Result.success()


@router.delete("/deleteBatch", response=Result)
def delete_batch(request, ids: List[int]):
    """批量删除管理员"""
    Admin.objects.filter(id__in=ids).delete()
    return Result.success()


@router.get("/selectAll", response=Result)
def select_all(request, name: str = ""):
    """查询所有数据"""
    data = Admin.objects.filter(name__contains=name)
    return Result.success(data)


@router.get("/selectById/{admin_id}", response=Result)
def select_by_id(request, admin_id: int):
    """根据ID查询数据"""
    data = Admin.objects.filter(id=admin_id).first()
    if not data:
        raise CustomException("数据不存在")
    return Result.success(data)


@router.get("/selectPage", response=Result)
def select_page(request, pageNum: int = 1, pageSize: int = 10, name: str = ""):
    """查询分页数据"""
    # 构建查询集（QuerySet)
    query = Admin.objects.all().order_by('-id')  # 按ID倒叙
    if name:
        query = query.filter(name__icontains=name)

    # 使用Django内置分页器
    paginator = Paginator(query, pageSize)
    # 获取当前页数据 防止页码越界
    current_page = paginator.get_page(pageNum)

    # 构造返回结构
    res_data = {
        "list": current_page.object_list,  # 列表数据
        "total": paginator.count  # 总条数
    }
    return Result.success(res_data)