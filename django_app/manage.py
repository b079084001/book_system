#!/usr/bin/env python
import sys
import os

if __name__ == "__main__":
    # 配置文件
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

    if len(sys.argv) == 1:
        sys.argv.append('runserver')
        sys.argv.append('9090')  # 这里你可以改成任何你想要的端口，比如9090
        print("提示：未检测到启动参数，已自动启动在http://127.0.0.1:9090")  # 可以使用命令参数修改端口python manage.py runserver 9999

    # 导入并执行命令
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)