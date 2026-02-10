# 鼠标滚轮控制脚本设计方案

## 1. 项目目标
开发一个简单的脚本工具，用于控制鼠标滚轮的上下滚动。主要应用场景可能包括自动浏览网页、阅读长文档或在特定软件中模拟滚动操作。

## 2. 技术选型
考虑到开发效率和跨平台兼容性（尽管当前环境为 Windows），推荐使用 **Python** 作为开发语言。

- **语言**: Python 3.x
- **核心库**: `pynput` (推荐) 或 `pyautogui`
  - `pynput`: 支持监控键盘/鼠标事件，适合制作“按下某键开始滚动”的交互式脚本。
  - `pyautogui`: 简单易用，适合定量的自动化脚本。

## 3. 功能模块设计

我们将提供两种模式的脚本实现方案：

### 方案 A: 综合防挂机模式 (Anti-AFK Mode)
启动脚本后，自动执行一系列保活操作（滚动、移动、点击），防止网页超时或系统锁屏。

- **功能**:
  - **自动滚动**: 向下滚动一定距离后自动回滚，保持页面活跃。
  - **微小移动 (New)**: 鼠标随机微小移动，模拟用户操作。
  - **自动点击 (New)**: 定时点击当前位置（可配置），防止 Session 过期。
  - **停止机制**: 监听键盘特定键（如 `Esc`）退出程序。

### 方案 B: 键盘控制滚动 (Keyboard Controlled)
通过按住键盘上的特定按键来模拟鼠标滚轮滑动，适合没有鼠标或需要辅助控制的场景。

- **功能**:
  - 按下 `PageUp` (或自定义键) -> 模拟向上滚动。
  - 按下 `PageDown` (或自定义键) -> 模拟向下滚动。
  - 支持调整滚动灵敏度。

## 4. 推荐实现路径 (Python + pynput)

使用 `pynput` 库，因为它既可以控制鼠标，也可以监听键盘，非常适合实现带交互的控制脚本。

### 代码结构示例

```python
import time
from pynput.mouse import Controller
from pynput import keyboard

# 配置
SCROLL_SPEED = 0.1  # 滚动间隔(秒)
SCROLL_STEPS = -1   # 负数向下，正数向上

def start_auto_scroll():
    mouse = Controller()
    running = True
    
    # ... 监听键盘 ESC 停止循环 ...
    
    while running:
        mouse.scroll(0, SCROLL_STEPS)
        time.sleep(SCROLL_SPEED)
```

## 5. 执行计划

1. **环境准备**:
   - 确认 Python 环境。
   - 安装依赖: `pip install pynput`

2. **开发**:
   - 编写 `auto_scroll.py` (实现自动滚动功能)。
   - (可选) 编写 `key_control.py` (实现键盘映射滚动)。

3. **测试**:
   - 在浏览器和文本编辑器中测试滚动效果。
   - 验证退出机制是否灵敏可靠。

## 6. 待确认事项
请确认您更倾向于哪种交互方式：
1. **全自动**：运行后自动滚，按键停。
2. **辅助控制**：按键时才滚。
