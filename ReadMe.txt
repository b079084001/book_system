Django +Vue3项目脚手架介绍
软件
Python3.13、MySQL8、Pycharm2024.1、NodeJS20+

技术栈
后端： Django + Ninja (web框架）+ mysqlclient
前端：Vue3 + ElementPlus + Axios
数据库： MySQL

相关官方文档
FastAPI: https://fastapi.tiangolo.com/
Vue: https://cn.vuejs.org/
Element-Plus: https://element-plus.org/

运行脚手架：
1.解压脚手架压缩包
2.导入SQL
3.设置编码：UTF-8
4.运行后端工程
1) 配置虚拟环境.venv
file-settings-Project Interpreter-Add Interpreter→Add Local Interpreter
2) 环境变量
系统变量配置：PYTHON_HOME
用户变量配置：path添加%PYTHON_HOME%\Scripts
python --version
pip -V
3) 配置Python pip的源
打开命令提示符，输入%APPDATA%进入Roaming目录。 创建pip文件夹（如果不存在）。
新建pip文件夹，在文件夹内创建 pip.ini，输入
[global]
index-url=http://pypi.tuna.tsinghua.edu.cn/simple
trusted-host=pypi.tuna.tsinghua.edu.cn
检查
pip config list
4) 安装依赖
cd django-app
pip install -r requirements.txt
5) 启动django-app
manage.py文件中启动
打开后端：http://127.0.0.1:9090
接口：http://127.0.0.1:9090/docs

5.运行后端工程
1) npm源
npm config set registry https://registry.npmmirror.com/
npm config list
2) 安装依赖
cd vue
npm install
3) 启动Vue3工程
npm run dev
打开前端：http://localhost:5173

6.开发流程
1) 数据库
2) 后端接口
开发model
开发api
配置api
3)前端
配置路由和菜单


脚手架内容
数据库：包含管理员 admin 的数据库 sql 脚本
后端：
．核心业务：包含 admin 模块的基本增、删、改、查接口，可以实现对 admin 表的基本操作；实现管理员的登录、个人信息维护、修改密码等接口；
．文件系统：包含文件上传和文件下载接口，可以上传文件并通过接口返回的 url 链接下载文件
．安全防护：内置 CORS 跨域全解方案，支持前后端分离部署；全局异常拦截机制
．工程化规范：统一封装返回结果，让接口返回数据更优雅
前端：
．基于Vue3响应式框架，采用 Element - Plus 构建高颜值、易操作的管理界面
· 提供管理员管理页面，内置检索、分页与增删改查交互；提供严谨的登录校验流程、密码修改保护，以及实
．封装统一的 axios 请求工具，内置全局请求／响应拦截，自动处理 BaseURL 动态配置时的个人信息维护功能
. Vite 构建：基于 Vite 开发的，速度更快，更现代化。