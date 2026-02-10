from pynput import keyboard
from pynput.mouse import Controller

# ================= 配置区域 =================
SCROLL_STEP_DOWN = -2  # 向下滚动的步长
SCROLL_STEP_UP = 2     # 向上滚动的步长
# ===========================================

mouse = Controller()

def on_press(key):
    try:
        if key == keyboard.Key.page_down:
            # 模拟向下滚动
            mouse.scroll(0, SCROLL_STEP_DOWN)
            # print("Down") # 调试用
        elif key == keyboard.Key.page_up:
            # 模拟向上滚动
            mouse.scroll(0, SCROLL_STEP_UP)
            # print("Up") # 调试用
        elif key == keyboard.Key.esc:
            print(">>> 程序退出")
            return False  # 停止监听
    except AttributeError:
        pass

def main():
    print("=== 键盘控制滚动脚本 ===")
    print(f"按 [PageDown] 向下滚动 (步长 {SCROLL_STEP_DOWN})")
    print(f"按 [PageUp]   向上滚动 (步长 {SCROLL_STEP_UP})")
    print("按 [Esc]      退出程序")
    print("========================")

    # suppress=False 让按键事件继续传递给系统
    # 如果想屏蔽原按键功能，可以将 suppress=True (注意可能会导致按键失效)
    with keyboard.Listener(on_press=on_press, suppress=False) as listener:
        listener.join()

if __name__ == "__main__":
    main()
