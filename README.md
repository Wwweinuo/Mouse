# 鼠标滚轮控制工具 (Mouse Scroll Control)

本项目包含两个 Python 脚本，用于通过代码控制鼠标滚轮的滚动。

## 功能列表

1.  **自动防挂机综合保活 (`auto_scroll.py`)**
    *   **核心功能**: 启动后，循环执行以下动作保持活跃：
        *   **滚动**: 向下滚动一点并回滚（防锁屏）。
        *   **微动**: 鼠标随机微小移动并复位（防判定静止）。
        *   **点击**: (可选) 定时模拟鼠标左键单击。
    *   **场景**: 防止网页超时、防止电脑锁屏、保持在线状态。

2.  **键盘控制滚动 (`key_control.py`)**
    *   通过键盘按键 (`PageUp`/`PageDown`) 触发鼠标滚轮事件。
    *   适合需要精确控制滚动的场景。

## 环境要求

*   Python 3.x
*   依赖库: `pynput`

## 安装

在终端中运行以下命令安装依赖：

```bash
pip install -r requirements.txt
# 或者
pip install pynput
```

*(如果遇到网络问题，请尝试使用国内镜像源)*
```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
```

## 使用方法

### 1. 自动滚动模式

运行脚本：
```bash
python auto_scroll.py
```

*   **Enter**: 开始/暂停滚动
*   **Esc**: 退出程序

*可在代码头部修改以下配置参数:*

*   **基础设置**:
    *   `SCROLL_INTERVAL`: 循环间隔 (秒)
*   **动作开关**:
    *   `ENABLE_MOVE`: 是否启用鼠标微小移动 (True/False)
    *   `ENABLE_CLICK`: 是否启用自动点击 (True/False) - **慎用**
*   **高级微调**:
    *   `MOVE_DISTANCE`: 移动距离像素
    *   `CLICK_INTERVAL`: 自动点击的最小间隔 (秒)

### 2. 键盘控制模式

运行脚本：
```bash
python key_control.py
```

*   **PageDown**: 向下滚动
*   **PageUp**: 向上滚动
*   **Esc**: 退出程序

*可在代码中修改 `SCROLL_STEP_DOWN` 和 `SCROLL_STEP_UP` 调整灵敏度*
