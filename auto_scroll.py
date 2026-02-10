import time
import threading
import random
from pynput.mouse import Controller, Button
from pynput import keyboard

# ================= 配置区域 =================
SCROLL_INTERVAL = 5.0  # 每次循环的基础间隔时间(秒)
SCROLL_STEPS = -2      # 滚动的幅度（负数向下，正数向上）
JITTER_DELAY = 0.5     # 向下滚动后停留多久再滚回来(秒)

# 新增功能配置
ENABLE_MOVE = True     # 是否启用鼠标微小移动
MOVE_DISTANCE = 20      # 移动距离(像素)
ENABLE_CLICK = True   # 是否启用自动点击 (默认关闭，需手动开启)
CLICK_INTERVAL = 60    # 点击间隔(秒)，避免点击过于频繁
# ===========================================

class AutoScroller:
    def __init__(self):
        self.mouse = Controller()
        self.scrolling = False
        self.running = True
        self.scroll_thread = threading.Thread(target=self._scroll_loop)
        self.scroll_thread.start()

        self.last_click_time = 0

    def _scroll_loop(self):
        """后台滚动循环"""
        while self.running:
            if self.scrolling:
                # 1. 向下(或按设定方向)滚动
                self.mouse.scroll(0, SCROLL_STEPS)
                
                # 2. 鼠标微小移动 (如果启用)
                if ENABLE_MOVE:
                    # 随机向右下移动一点
                    dx = random.randint(1, MOVE_DISTANCE)
                    dy = random.randint(1, MOVE_DISTANCE)
                    self.mouse.move(dx, dy)

                # 3. 自动点击 (如果启用)
                current_time = time.time()
                if ENABLE_CLICK and (current_time - self.last_click_time > CLICK_INTERVAL):
                    self.mouse.click(Button.left, 1)
                    self.last_click_time = current_time
                    # print(">>> Auto Clicked")

                # 4. 停留片刻
                time.sleep(JITTER_DELAY)
                
                # 5. 反向操作 (回滚 + 移回)
                self.mouse.scroll(0, -SCROLL_STEPS)
                if ENABLE_MOVE:
                    self.mouse.move(-dx, -dy) # 移回原位
                
                # 6. 等待下一次循环
                time.sleep(SCROLL_INTERVAL)
            else:
                # 如果未开始滚动，稍微休眠避免空转占用 CPU
                time.sleep(0.1)

    def start_scrolling(self):
        self.scrolling = True
        self.last_click_time = time.time()
        print(f">>> 开始防挂机模式 (滚动:Yes, 移动:{ENABLE_MOVE}, 点击:{ENABLE_CLICK})")

    def stop_scrolling(self):
        self.scrolling = False
        print(">>> 暂停滚动")

    def toggle_scrolling(self):
        if self.scrolling:
            self.stop_scrolling()
        else:
            self.start_scrolling()

    def exit(self):
        self.running = False
        self.scroll_thread.join()
        print(">>> 程序退出")

def on_press(key, scroller):
    try:
        if key == keyboard.Key.esc:
            scroller.exit()
            return False  # 停止监听
        elif key == keyboard.Key.enter:
            scroller.toggle_scrolling()
    except AttributeError:
        pass

def main():
    print("=== 自动防挂机综合保活脚本 ===")
    print(f"设置: 间隔={SCROLL_INTERVAL}s")
    print(f"功能: [滚动] 启用, [移动] {ENABLE_MOVE}, [点击] {ENABLE_CLICK}")
    if ENABLE_CLICK:
        print(f"警告: 已启用自动点击 (间隔 {CLICK_INTERVAL}s)，请注意光标位置！")
    
    print("操作说明:")
    print("  [Enter] : 开始/暂停滚动")
    print("  [Esc]   : 退出程序")
    print("====================")

    scroller = AutoScroller()

    # 监听键盘事件
    with keyboard.Listener(on_press=lambda k: on_press(k, scroller)) as listener:
        listener.join()

if __name__ == "__main__":
    main()
