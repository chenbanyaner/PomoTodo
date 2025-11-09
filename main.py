import time
import threading
from os.path import join, dirname
import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame


ALARM_SOUND_PATH = join(dirname(__file__), "mp3", "alarm", "wood.mp3")
TICK_SOUND_DIR = join(dirname(__file__), "mp3", "ticking")
TICK_SOUND_TYPE = {
    "1": "fast.mp3",
    "2": "slow.mp3",
    "3": "white.mp3",
    "4": "brown.mp3",
}


class PomoTodo:
    def __init__(self):
        # 隐藏 pygame 启动提示信息
        
        pygame.mixer.init()
        self.tick_sound = None
        self.alarm_sound = None
        self.work_time = 25 * 60  # 25分钟
        self.break_time = 5 * 60  # 5分钟

    def get_tick_sound_type(self):
        while True:
            print("")
            print("🎧️ 设置环境声 —— 数字 + 回车（直接回车为“滴答-慢”）")
            print("")
            print("【1】滴答-快")
            print("【2】滴答-慢")
            print("【3】白噪声")
            print("【4】棕噪声")
            print("【q】退出")
            print("")
            sound_type = input("🔢 请输入:").strip()
            if sound_type not in ["1", "2", "3", "4", "q", ""]:
                continue
            return sound_type or "2"

    def tick_loop(self):
        """滴答声循环"""
        self.tick_sound.play(loops=-1)

    def countdown(self, seconds, mode):
        """显示倒计时"""
        for i in range(seconds, -1, -1):
            mins, secs = divmod(i, 60)
            print(f"\r{mode} : {mins:02d}:{secs:02d}", end="")
            time.sleep(1)
        print()

    def start(self):
        while True:
            """开始一个番茄周期"""
            # 设置环境声
            tick_sound_type = self.get_tick_sound_type()
            if tick_sound_type == "q":
                break
            tick_sound_path = join(TICK_SOUND_DIR, TICK_SOUND_TYPE[tick_sound_type])
            self.tick_sound = pygame.mixer.Sound(tick_sound_path)
            self.alarm_sound = pygame.mixer.Sound(ALARM_SOUND_PATH)

            # 工作时间开始
            tick_thread = threading.Thread(target=self.tick_loop, daemon=True)
            # tick_thread.daemon = True
            tick_thread.start()

            # 显示倒计时
            self.countdown(self.work_time, "💻️ 开始工作")
            self.tick_sound.stop()

            # 休息时间开始
            self.alarm_sound.play()
            self.countdown(self.break_time, "☕️ 开始休息")
            self.alarm_sound.play()


if __name__ == "__main__":
    timer = PomoTodo()
    try:
        timer.start()
    except KeyboardInterrupt:
        print("\n退出")
