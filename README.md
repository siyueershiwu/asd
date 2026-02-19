# 贪吃蛇游戏

一个使用 Python 和 Pygame 开发的中文贪吃蛇游戏。

## 功能特性

- 中文界面显示
- 5 种难度级别可选
- 食物生成与碰撞检测
- 得分计算与显示
- 游戏暂停/继续功能
- 字体自动下载（无中文字体时）

## 环境要求

- Python 3.7+
- Pygame

## 安装

```bash
# 创建虚拟环境（可选）
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # macOS/Linux

# 安装依赖
pip install pygame
```

## 运行

```bash
python snake_game.py
```

## 操作说明

| 按键 | 功能 |
|------|------|
| ↑ ↓ ← → | 控制蛇的移动方向 |
| Enter / Space | 确认选择 |
| P / Esc | 暂停游戏 |
| Q | 暂停时返回主菜单 |
| R | 游戏结束后重新开始 |

## 游戏规则

- 使用方向键控制蛇的移动
- 吃掉红色食物获得分数
- 每次吃到食物，蛇身变长
- 撞墙或咬到自己则游戏结束
- 难度越高，蛇移动速度越快

## 难度等级

| 等级 | 名称 | 速度 |
|------|------|------|
| 1 | 非常简单 | 慢 |
| 2 | 简单 | 较慢 |
| 3 | 中等 | 一般 |
| 4 | 困难 | 较快 |
| 5 | 非常困难 | 快 |

## 文件结构

```
.
├── snake_game.py      # 主游戏代码
├── font_manager.py    # 字体管理模块
└── README.md          # 说明文档
```

## 字体说明

游戏会自动检测系统中是否有中文字体，如无则从网络下载思源宋体（Noto Sans SC）。

支持的字体（按优先级）：
- Windows: 微软雅黑、宋体、Arial Unicode
- macOS: 黑体、PingFang
- Linux: Noto Sans CJK、WenQuanYi
