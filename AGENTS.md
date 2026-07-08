# 御源家居 — 企业官网项目

## 项目简介
御源家居品牌官网，家居源头工厂展示平台。Django 6 + Vue 3 前后端分离架构，SimpleUI 后台管理，SQLite 数据库。

## 快速启动

### 1. 启动 Django 服务器
```powershell
cd 企业官网。
.\.venv\Scripts\python manage.py runserver 0.0.0.0:8080
```
访问 http://127.0.0.1:8080/

### 2. 前端开发模式（热更新）
```powershell
cd frontend
npm run dev
```
访问 http://localhost:3000/

### 3. 构建前端
```powershell
cd frontend
npm run build
```

## 项目结构
```
企业官网。/
├── config/                    # Django 项目配置
│   ├── settings.py            # 主配置（SimpleUI菜单、CORS、数据库等）
│   └── urls.py                # 路由配置
├── frontend/                  # Vue 3 前端
│   ├── src/
│   │   ├── views/             # 5 个页面组件
│   │   │   ├── Home.vue       # 首页（品牌故事+数据+精选系列+合作伙伴）
│   │   │   ├── Product.vue    # 产品中心（22款产品+分类筛选+爆款表+材质）
│   │   │   ├── Factory.vue    # 工厂实力（产能数据+设备+品控+认证）
│   │   │   ├── Custom.vue     # 高端定制（流程+材质+案例+计价表）
│   │   │   └── Contact.vue    # 联系我们（8字段表单+FAQ）
│   │   ├── router/index.js    # 路由配置（5个页面路由）
│   │   ├── App.vue            # 主布局（导航栏6按钮：首页/产品/工厂/定制/联系/后台）
│   │   ├── main.js            # 入口
│   │   └── style.css          # 全局样式（纯白背景，金色点缀，无圆角）
│   ├── dist/                  # 构建产物
│   ├── index.html
│   └── vite.config.js         # base: "/static/", 代理 /api -> Django
├── main/                      # Django 应用
│   ├── models.py              # Contract 模型（contact/phone/company/project_type/quantity/city/budget/remark/created_at）
│   ├── views.py               # API: POST /api/contact/ (支持JSON和FormData)
│   ├── admin.py               # 后台配置（列表字段/筛选/搜索/详情分组）
│   └── migrations/            # 数据库迁移文件
├── db.sqlite3                 # SQLite 数据库
├── manage.py
└── AGENTS.md
```

## 导航菜单
| 按钮 | 路由 | 说明 |
|------|------|------|
| 首页 | / | 品牌故事+数据+精选系列+流程+合作伙伴 |
| 产品 | /product | 分类筛选(沙发/餐桌/床具/柜类/茶台)+爆款推荐+材质说明 |
| 工厂 | /factory | 产能数据+进口设备表+品控流程+资质认证+参观指引 |
| 定制 | /custom | 6步流程+精选材质+定制案例+计价参考表 |
| 联系 | /contact | 联系信息+表单(联系人/电话/公司/项目类型/数量/城市/预算/需求)+FAQ |
| 后台 | /admin/ | 新标签页打开，需登录(账号: gze, 密码: 996452ab) |

## API 接口
### 提交询价单
- URL: `POST /api/contact/`
- Content-Type: application/json 或 multipart/form-data
- 字段: contact, phone, company, projectType, quantity, city, budget, remark
- 成功返回: `{"status": "ok", "message": "...", "id": N}`

## 数据库
- 数据库文件：`db.sqlite3`
- 表名：`contract`
- 字段：id, contact, phone, company, project_type, quantity, city, budget, remark, created_at
- 可用 Navicat 等工具直接打开 db.sqlite3 查看数据

## 后台管理
- 地址：http://127.0.0.1:8080/admin/
- 超级管理员：gze / 996452ab
- SimpleUI 菜单：联系表单 → 询价记录（展示所有提交数据，支持搜索/筛选/导出）

## 常用命令
```powershell
# 激活虚拟环境
.venv\Scripts\Activate.ps1

# 数据库迁移
.venv\Scripts\python manage.py makemigrations
.venv\Scripts\python manage.py migrate

# 创建超级管理员
.venv\Scripts\python manage.py createsuperuser

# 安装 Python 包
.venv\Scripts\python -m pip install <包名>

# 安装前端依赖（在 frontend 目录下）
npm install <包名>
```

## 技术栈
- 后端: Python 3.14 / Django 6.0.7 / SimpleUI / DRF / SQLite
- 前端: Vue 3 / Vue Router 4 / Vite 8 / Axios
- 样式: 纯白背景 + 金色点缀 + 无圆角 + 高级感
