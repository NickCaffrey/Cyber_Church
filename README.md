# Cyber Altar (赛博祭坛)

面向期末考试大学生的轻量互动网站：按学科祭坛进行匿名祈祷，并在祈愿墙查看最新与热门内容。

## 功能概览

- 六大学科祭坛（数学/物理/化学/计算机/经济学/文学）
- 学科图标入口 -> 学科人物列表 -> 人物详情页
- 人物供奉动作（送花、购买脑子）与实时计数
- 匿名祈祷发布（发布前声明确认）
- 祈愿墙双列展示（最新 + 热门）
- 点赞机制（会话去重）
- 基础风控（敏感词拦截、隐私信息拦截、频率限制）
- Flask-Admin 管理后台（审核、置顶、敏感词管理）

## 技术栈

- Flask
- Flask-SQLAlchemy
- Flask-Admin
- SQLite
- Pytest

## 本地启动

1. 安装依赖

```bash
pip install -r requirements.txt
```

2. 启动应用

```bash
python run.py
```

3. 访问地址

- 前台首页: http://127.0.0.1:5000/
- 祈愿墙: http://127.0.0.1:5000/wall
- 人物详情示例: http://127.0.0.1:5000/altar/math/figure/1
- 后台登录: http://127.0.0.1:5000/admin/login

## 默认后台账号

可通过环境变量覆盖：

- `ADMIN_USERNAME` (默认 `admin`)
- `ADMIN_PASSWORD` (默认 `cyberchurch`)

## 关键环境变量

- `SECRET_KEY`
- `DATABASE_URL` (默认 `sqlite:///cyber_altar.db`)
- `PRAYER_RATE_LIMIT_COUNT` (默认 1)
- `PRAYER_RATE_LIMIT_WINDOW` (默认 60 秒)
- `LIKE_RATE_LIMIT_COUNT` (默认 3)
- `LIKE_RATE_LIMIT_WINDOW` (默认 10 秒)
- `PRAYER_MAX_LENGTH` (默认 300)

## 运行测试

```bash
pytest
```

## 免责声明

本项目用于考试季娱乐与学习激励，不替代现实备考，不提供宗教服务。
