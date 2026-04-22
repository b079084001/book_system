# 文件的上传和下载
import os
import shutil

from django.http import FileResponse
from ninja import File, UploadedFile, Router

from core.api.base import Result
from core.exceptions import CustomException

UPLOAD_DIR = "files"
router = Router()


# 文件上传
@router.post("/upload")
def upload_file(request, file: UploadedFile = File(...)):
    """
    上传单个文件
    """
    try:
        # 获取协议(http 或 https)
        scheme = request.scheme
        # 获取域名及端口(127.0.0.1:9090)
        host = request.get_host()
        # 确保目录存在
        if not os.path.exists(UPLOAD_DIR):
            os.mkdir(UPLOAD_DIR)
        # 获取文件信息
        file_location = os.path.join(UPLOAD_DIR, file.name)
        # 保存文件
        with open(file_location, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        # 拼接返回的URL
        file_url = f"{scheme}://{host}/files/download/{file.name}"
    except Exception as e:
        print(f"文件上传报错了：{e}")
        return Result.error(msg="文件上传报错")
    return Result.success(file_url)


# 文件下载
@router.get("/download/{name}")
def download_file(request, name: str):
    """下载文件"""
    file_path = os.path.join(UPLOAD_DIR, name)
    if not os.path.exists(file_path):
        raise CustomException("文件不存在")
    response = FileResponse(open(file_path, 'rb'))
    # 设置响应头，强制浏览器弹出"另存为"对话框
    # filename是浏览器下载时默认显示的名字
    response['Content-Type'] = 'application/octet-stream'
    response["Content-Disposition"] = f"attachment; filename={name}"
    return response
