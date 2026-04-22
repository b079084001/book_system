import os
from pathlib import Path

# 项目根目录
BASE_DIR = Path(__file__).resolve().parent.parent

# 安全密钥（上线必须修改）
SECRET_KEY = 'OINGGEGE' # 随便写个长字符串

# 调试模式
DEBUG = True  # 上线需要改成False
ALLOWED_HOSTS = ['*']

# 跨域配置（完整）
CORS_ALLOW_ALL_ORIGINS = True
CORS_ALLOW_METHODS = ['*']
CORS_ALLOW_HEADERS = ['*']

# 文件上传大小限制（100MB）（默认是2.5MB，即2621440字节）
# 这个参数控制内存中允许的数据量
DATA_UPLOAD_MAX_MEMORY_SIZE = 104857600 # 100*1024*1024
# 同时也建议配置这个（限制文件字段的大小）
FILE_UPLOAD_MAX_MEMORY_SIZE = 104857600

# 静态文件
STATIC_URL = '/static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'static')

# 模板
TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
            ],
        },
    },
]

# 应用注册
INSTALLED_APPS = [
    'django.contrib.staticfiles',
    'corsheaders',
    'ninja',
    'core', # 自定义核心包
    'django_app', # 你的App名字
]

# 中间件（顺序非常重要）
MIDDLEWARE = [
    'corsheaders.middleware.CorsMiddleware',	# 必须放在最前面
    'django.middleware.common.CommonMiddleware', # 处理斜杠后缀等
]

# 主路由
ROOT_URLCONF = 'core.urls' # 指向你的urls.py

# 数据库配置
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'book_system', # 【必配】数据库名称
        'USER': 'root',
        'PASSWORD': '123456',  # 【必配】数据库密码
        'HOST': '127.0.0.1',
        'PORT': '3306',
        'OPTIONS': {
            'charset': 'utf8mb4'
        }
    }
}

# 时区
TIME_ZONE = 'Asia/Shanghai'
USE_TZ = False