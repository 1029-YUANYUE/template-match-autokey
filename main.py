import cv2
import pyautogui
import numpy as np
import time
import mss
import os
import threading
import queue
import tkinter as tk
from tkinter import scrolledtext, ttk

# ====================== 主题颜色（暗蓝绿色）======================
COLOR_BG = "#0d2b2b"
COLOR_PANEL = "#143d3d"
COLOR_BTN = "#1a5c5c"
COLOR_BTN_HOVER = "#237a7a"
COLOR_BTN_RUN = "#8b2d2d"
COLOR_BTN_RUN_HOVER = "#a83838"
COLOR_TEXT = "#d4f0f0"
COLOR_ACCENT = "#36b8b8"
COLOR_LOG_INFO = "#88d8d8"
COLOR_LOG_SUCCESS = "#5dd39e"
COLOR_LOG_WARN = "#ffd166"
COLOR_LOG_ERROR = "#ef476f"

# ====================== 全局配置 ======================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DETECT_AREA = (0, 0, 1000, 700)
DETECT_INTERVAL = 0.001
FAST_DETECT_INTERVAL = 0.02
DEFAULT_CLICK_INTERVAL = 0.05
SCALE_FACTOR = 0.5
SWITCH_COOLDOWN = 3

# ====================== 脚本配置 ======================
# 每个 key 对应一套独立模板目录 + 按键配置
# 界面下拉框 / 自动识别 switch_to 都用这里的 key 来切换
SCRIPT_CONFIGS = {
    "脚本1": {
        "template_dir": os.path.join(BASE_DIR, "templates"),
        "pattern_config": [
            # ========== 切换脚本（最高优先级）==========
            {"template_path": "stop.png", "switch_to": "脚本2", "thresh": 0.7},
            {"template_path": "stop2.png", "switch_to": "脚本2", "thresh": 0.7},

            # ========== w键 ==========
            {"template_path": "target2.png", "key": "w", "press_time": 0.1, "thresh": 0.8, "click_times": 1, "click_interval": 0.1},
            {"template_path": "T6.png", "key": "w", "press_time": 0.1, "thresh": 0.85, "click_times": 5, "click_interval": 0.05},
            {"template_path": "target12.png", "key": "w", "press_time": 0.1, "thresh": 0.85, "click_times": 1, "click_interval": 0.05},

            # ========== esc键 ==========
            {"template_path": "t4.png", "key": "esc", "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 0.05},
            {"template_path": "A5.png", "key": "esc", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "A8.png", "key": "esc", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "A9.png", "key": "esc", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "A10.png", "key": "esc", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target34.png", "key": "esc", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},

            # ========== f键 ==========
            {"template_path": "T7.png", "key": "f", "press_time": 0.1, "thresh": 0.8, "click_times": 5, "click_interval": 0.05},

            # ========== o键 ==========
            {"template_path": "c6.png", "key": "o", "press_time": 0.1, "thresh": 0.75, "click_times": 5, "click_interval": 0.05},
            {"template_path": "target5.png", "key": "o", "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},

            # ========== y / 2 / l / c ==========
            {"template_path": "c5.png", "key": "y", "press_time": 0.1, "thresh": 0.7, "click_times": 5, "click_interval": 0.05},
            {"template_path": "d2.png", "key": "2", "press_time": 0.1, "thresh": 0.75, "click_times": 5, "click_interval": 0.05},
            {"template_path": "c1.png", "key": "l", "press_time": 0.1, "thresh": 0.9, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target9.png", "key": "c", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target24.png", "key": "c", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},

            # ========== shift键 ==========
            {"template_path": "target22.png", "key": "shiftleft", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target7.png", "key": "shiftleft", "press_time": 2.75, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},

            # ========== 其他单键 ==========
            {"template_path": "target4.png", "key": "p", "press_time": 0.1, "thresh": 0.8, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target6.png", "key": "x", "press_time": 0.1, "thresh": 0.8, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target13.png", "key": "f1", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target21.png", "key": "d", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target23.png", "key": "f5", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target26.png", "key": "a", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target27.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target29.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target30.png", "key": "g", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "shibai.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "z1.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},

            # ========== 组合键 ==========
            {"template_path": "c3.png", "key": ["k", "f", "l"], "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "11.png", "key": ["k", "k", "k", "f", "l"], "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "10.png", "key": ["k", "f", "l"], "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target3.png", "key": ["space", "f1", "a"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 0.05},
            {"template_path": "target39.png", "key": ["space", "f1", "a"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 1},
            {"template_path": "target40.png", "key": ["space", "f1", "a"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 1},
            {"template_path": "target8.png", "key": ["u", "h", "j", "m", "n"], "press_time": 0.1, "thresh": 0.85, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target28.png", "key": ["g", "7", "2"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target25.png", "key": ["c", "7", "2"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
        ],
    },
    "脚本2": {
        "template_dir": os.path.join(BASE_DIR, "templates2"),
        "pattern_config": [
            # ========== 切换脚本 ==========
            {"template_path": "stop.png", "switch_to": "脚本1", "thresh": 0.8},
            {"template_path": "stop2.png", "switch_to": "脚本1", "thresh": 0.8},

            # ========== w键 ==========
            {"template_path": "target2.png", "key": "w", "press_time": 0.1, "thresh": 0.9, "click_times": 1, "click_interval": 0.1},
            {"template_path": "T6.png", "key": "w", "press_time": 0.1, "thresh": 0.9, "click_times": 1, "click_interval": 0.05},
            {"template_path": "c7.png", "key": "w", "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target12.png", "key": "w", "press_time": 0.1, "thresh": 0.85, "click_times": 1, "click_interval": 0.05},
            {"template_path": "k3.png", "key": "w", "press_time": 0.1, "thresh": 0.85, "click_times": 1, "click_interval": 0.05},

            # ========== esc键 ==========
            {"template_path": "1.png", "key": "esc", "press_time": 0.1, "thresh": 0.8, "click_times": 5, "click_interval": 0.05},
            {"template_path": "3.png", "key": "esc", "press_time": 0.1, "thresh": 0.8, "click_times": 5, "click_interval": 0.05},

            # ========== f键 ==========
            {"template_path": "T7.png", "key": "f", "press_time": 0.1, "thresh": 0.8, "click_times": 5, "click_interval": 0.05},

            # ========== o / y / 2 / l / c ==========
            {"template_path": "c6.png", "key": "o", "press_time": 0.1, "thresh": 0.75, "click_times": 5, "click_interval": 0.05},
            {"template_path": "k1.png", "key": "h", "press_time": 0.1, "thresh": 0.75, "click_times": 5, "click_interval": 0.05},
            {"template_path": "target5.png", "key": "o", "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
            {"template_path": "c5.png", "key": "y", "press_time": 0.1, "thresh": 0.7, "click_times": 5, "click_interval": 0.05},
            {"template_path": "d2.png", "key": "2", "press_time": 0.1, "thresh": 0.75, "click_times": 5, "click_interval": 0.05},
            {"template_path": "c1.png", "key": "l", "press_time": 0.1, "thresh": 0.9, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target9.png", "key": "c", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target24.png", "key": "c", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},

            # ========== shift键 ==========
            {"template_path": "target22.png", "key": "shiftleft", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target7.png", "key": "shiftleft", "press_time": 2.75, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},

            # ========== 其他单键 ==========
            {"template_path": "4.png", "key": "b", "press_time": 0.1, "thresh": 0.8, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target6.png", "key": "x", "press_time": 0.1, "thresh": 0.8, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target13.png", "key": "f1", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target21.png", "key": "d", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "2.png", "key": "f5", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target26.png", "key": "a", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target27.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target29.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target30.png", "key": "g", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "k4.png", "key": "g", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "shibai.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "z1.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
            {"template_path": "w.png", "key": "f5", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},

            # ========== 组合键 ==========
            {"template_path": "c3.png", "key": ["k", "f", "l"], "press_time": 0.1, "thresh": 0.7, "click_times": 2, "click_interval": 0.05},
            {"template_path": "target3.png", "key": ["space", "f1", "a"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 0.05},
            {"template_path": "target39.png", "key": ["space", "f1", "a"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 1},
            {"template_path": "target40.png", "key": ["space", "f1", "a"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 1},
            {"template_path": "target8.png", "key": ["u", "h", "j", "m", "n"], "press_time": 0.1, "thresh": 0.85, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target28.png", "key": ["g", "7", "2"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
            {"template_path": "target25.png", "key": ["c", "7", "2"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
            {"template_path": "k2.png", "key": ["k", "f","]","/","'"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
        ],
    },
    "脚本3": {
            "template_dir": os.path.join(BASE_DIR, "templates2"),
            "pattern_config": [
                # ========== 切换脚本 ==========
                {"template_path": "stop.png", "switch_to": "脚本1", "thresh": 0.8},
                {"template_path": "stop2.png", "switch_to": "脚本1", "thresh": 0.8},
    
                # ========== w键 ==========
                {"template_path": "target2.png", "key": "w", "press_time": 0.1, "thresh": 0.9, "click_times": 1, "click_interval": 0.1},
                {"template_path": "T6.png", "key": "w", "press_time": 0.1, "thresh": 0.9, "click_times": 1, "click_interval": 0.05},
                {"template_path": "c7.png", "key": "w", "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target12.png", "key": "w", "press_time": 0.1, "thresh": 0.85, "click_times": 1, "click_interval": 0.05},
                {"template_path": "k3.png", "key": "w", "press_time": 0.1, "thresh": 0.85, "click_times": 1, "click_interval": 0.05},
    
                # ========== esc键 ==========
                {"template_path": "1.png", "key": "esc", "press_time": 0.1, "thresh": 0.8, "click_times": 5, "click_interval": 0.05},
                {"template_path": "3.png", "key": "esc", "press_time": 0.1, "thresh": 0.8, "click_times": 5, "click_interval": 0.05},
    
                # ========== f键 ==========
                {"template_path": "T7.png", "key": "f", "press_time": 0.1, "thresh": 0.8, "click_times": 5, "click_interval": 0.05},
    
                # ========== o / y / 2 / l / c ==========
                {"template_path": "k1.png", "key": ["b","b"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
                {"template_path": "k5.png", "key": ["b"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
                {"template_path": "c6.png", "key": ["f9","f9","f11","b"], "press_time": 0.1, "thresh": 0.8, "click_times": 5, "click_interval": 0.05},
                {"template_path": "target5.png", "key": "o", "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
                {"template_path": "c5.png", "key": "y", "press_time": 0.1, "thresh": 0.7, "click_times": 5, "click_interval": 0.05},
                {"template_path": "d2.png", "key": "2", "press_time": 0.1, "thresh": 0.75, "click_times": 5, "click_interval": 0.05},
                {"template_path": "c1.png", "key": "l", "press_time": 0.1, "thresh": 0.9, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target9.png", "key": "c", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target24.png", "key": "c", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
    
                # ========== shift键 ==========
                {"template_path": "target22.png", "key": "shiftleft", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target7.png", "key": "shiftleft", "press_time": 2.75, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
    
                # ========== 其他单键 ==========
                {"template_path": "4.png", "key": "b", "press_time": 0.1, "thresh": 0.8, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target6.png", "key": "x", "press_time": 0.1, "thresh": 0.8, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target13.png", "key": "f1", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target21.png", "key": "d", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "2.png", "key": "f5", "press_time": 0.1, "thresh": 0.65, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target26.png", "key": "a", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target27.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target29.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target30.png", "key": "g", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "k4.png", "key": "g", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "shibai.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "z1.png", "key": "7", "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
    
                # ========== 组合键 ==========
                {"template_path": "c3.png", "key": ["k", "f", "l"], "press_time": 0.1, "thresh": 0.7, "click_times": 2, "click_interval": 0.05},
                {"template_path": "target3.png", "key": ["space", "f1", "a","1","2"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 0.05},
                {"template_path": "target39.png", "key": ["space", "f1", "a","1","2"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 1},
                {"template_path": "target40.png", "key": ["space", "f1", "a","1","2"], "press_time": 0.1, "thresh": 0.9, "click_times": 5, "click_interval": 1},
                {"template_path": "target8.png", "key": ["u", "h", "j", "m", "n"], "press_time": 0.1, "thresh": 0.85, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target28.png", "key": ["g", "7", "2"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
                {"template_path": "target25.png", "key": ["c", "7", "2"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
                {"template_path": "k2.png", "key": ["k", "f","]","/","'"], "press_time": 0.1, "thresh": 0.75, "click_times": 1, "click_interval": 0.05},
        ],
    },
    "脚本4": {
            "template_dir": os.path.join(BASE_DIR, "t3"),
            "pattern_config": [
                {"template_path": "1.png", "key": ["f11","g"], "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
                {"template_path": "2.png", "key": ["f11","g"], "press_time": 0.1, "thresh": 0.7, "click_times": 1, "click_interval": 0.05},
        ],
    },
}

# ====================== 运行时状态 ======================
current_script = list(SCRIPT_CONFIGS.keys())[0]
loaded_templates = []
trigger_count = 0
is_running = False
stop_event = threading.Event()
log_queue = queue.Queue()

# i键计数 / target34计数
I_PRESS_COUNT = 0
I_PRESS_THRESHOLD = 3
TARGET34_ESC_COUNT = 0
TARGET34_ESC_THRESHOLD = 10

last_switch_time = 0


# ====================== 基础工具函数 ======================
def log(msg, level="info"):
    log_queue.put((f"[{time.strftime('%H:%M:%S')}] {msg}", level))


def make_grab(sct, monitor):
    """返回绑定了当前线程 mss 实例的截图闭包（线程安全，各线程互不干扰）"""
    def grab():
        img = np.array(sct.grab(monitor))
        bgr = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
        if SCALE_FACTOR != 1.0:
            bgr = cv2.resize(bgr, (0, 0), fx=SCALE_FACTOR, fy=SCALE_FACTOR, interpolation=cv2.INTER_LINEAR)
        return bgr
    return grab


def load_templates(configs):
    """加载模板图片，返回 [{'temp': ndarray, 'cfg': dict}, ...]"""
    template_dir = SCRIPT_CONFIGS[current_script]["template_dir"]
    loaded, missing = [], []
    for cfg in configs:
        cfg.setdefault("click_times", 1)
        if not isinstance(cfg.get("click_interval"), (int, float)) or cfg["click_interval"] < 0:
            cfg["click_interval"] = DEFAULT_CLICK_INTERVAL
        temp = cv2.imread(os.path.join(template_dir, cfg["template_path"]))
        if temp is None:
            missing.append(cfg["template_path"])
            continue
        if SCALE_FACTOR != 1.0:
            temp = cv2.resize(temp, (0, 0), fx=SCALE_FACTOR, fy=SCALE_FACTOR, interpolation=cv2.INTER_LINEAR)
        loaded.append({"temp": temp, "cfg": cfg})
    if missing:
        log(f"模板缺失，已跳过：{', '.join(missing)}", "warn")
    return loaded


def is_pattern_matched(temp, screen_img, thresh):
    h, w = temp.shape[:2]
    if h > screen_img.shape[0] or w > screen_img.shape[1]:
        return False
    return np.max(cv2.matchTemplate(screen_img, temp, cv2.TM_CCOEFF_NORMED)) >= thresh


def find_matched_pattern(screen_img):
    for item in loaded_templates:
        if is_pattern_matched(item["temp"], screen_img, item["cfg"]["thresh"]):
            return item["cfg"]
    return None


# ====================== 计数 & 切换 ======================
def force_press_y():
    global I_PRESS_COUNT
    log(f"已达到{I_PRESS_THRESHOLD}次i键长按，自动按下y键", "info")
    pyautogui.press("y")
    I_PRESS_COUNT = 0


def check_target34_esc():
    global TARGET34_ESC_COUNT
    TARGET34_ESC_COUNT += 1
    log(f"[计数] esc触发：{TARGET34_ESC_COUNT}/{TARGET34_ESC_THRESHOLD}", "info")
    if TARGET34_ESC_COUNT >= TARGET34_ESC_THRESHOLD:
        log(f"esc触发达{TARGET34_ESC_THRESHOLD}次，自动按F5", "warn")
        pyautogui.press("f5")
        TARGET34_ESC_COUNT = 0


def switch_script(target, manual=False):
    """同 GUI 内切换脚本配置（不新开窗口/进程）"""
    global current_script, loaded_templates, last_switch_time
    global I_PRESS_COUNT, TARGET34_ESC_COUNT, trigger_count

    if target not in SCRIPT_CONFIGS:
        log(f"脚本不存在：{target}", "error")
        return
    if target == current_script:
        return

    now = time.time()
    if not manual and now - last_switch_time < SWITCH_COOLDOWN:
        log(f"切换冷却中，请{SWITCH_COOLDOWN - (now - last_switch_time):.1f}秒后再试", "warn")
        return

    was_running = is_running
    if was_running:
        stop_event.set()
        time.sleep(0.3)  # 等待旧检测线程退出（长按循环最多0.02s检查一次，0.3s足够）

    old = current_script
    current_script = target
    I_PRESS_COUNT = TARGET34_ESC_COUNT = trigger_count = 0
    last_switch_time = now

    log(f"切换脚本：{old} -> {target}", "success")
    loaded_templates = load_templates(SCRIPT_CONFIGS[target]["pattern_config"])
    if not loaded_templates:
        log("切换失败：未加载到模板，切回原脚本", "error")
        current_script = old
        loaded_templates = load_templates(SCRIPT_CONFIGS[old]["pattern_config"])
        return
    log(f"模板加载完成，共{len(loaded_templates)}张", "success")

    if was_running:
        stop_event.clear()
        threading.Thread(target=detection_worker, daemon=True).start()
        log("检测已自动重启", "info")


# ====================== 按键执行 ======================
def trigger_action(cfg, grab):
    """执行按键动作。grab 是当前检测线程私有的截图函数。"""
    global trigger_count, I_PRESS_COUNT

    # 脚本切换
    if "switch_to" in cfg:
        trigger_count += 1
        log(f"检测到切换图片：{cfg['template_path']}", "accent")
        switch_script(cfg["switch_to"])
        time.sleep(0.5)
        return

    # target34 计数
    if cfg["template_path"] == "target34.png" and cfg.get("key") == "esc":
        check_target34_esc()

    key = cfg["key"]
    press_time = cfg["press_time"]
    click_times = cfg["click_times"] if isinstance(cfg.get("click_times"), int) and cfg["click_times"] >= 1 else 1
    click_interval = cfg["click_interval"]
    trigger_count += 1

    # 查找原始模板（用于长按时检测图案是否消失）
    origin_temp = next((it["temp"] for it in loaded_templates if it["cfg"]["template_path"] == cfg["template_path"]), None)

    # --- 多键组合 ---
    if isinstance(key, list):
        log(f"触发组合键：{key}，共{click_times}轮", "success")
        for i in range(click_times):
            if stop_event.is_set():
                break
            for k in key:
                pyautogui.press(k)
                time.sleep(0.05)
            if i < click_times - 1:
                time.sleep(click_interval)
        return

    # --- 长按 ---
    if press_time > 0.1:
        log(f"长按按键：{key}，时长{press_time}秒", "success")
        completed = False
        try:
            pyautogui.keyDown(key)
            start = time.time()
            while time.time() - start < press_time and not stop_event.is_set():
                if origin_temp is not None and not is_pattern_matched(origin_temp, grab(), cfg["thresh"]):
                    log(f"图案消失，终止{key}长按", "info")
                    completed = True
                    break
                time.sleep(FAST_DETECT_INTERVAL)
            else:
                if not stop_event.is_set():
                    completed = True
        finally:
            pyautogui.keyUp(key)

        if key == "i" and completed:
            I_PRESS_COUNT += 1
            log(f"i键长按计数：{I_PRESS_COUNT}/{I_PRESS_THRESHOLD}", "info")
            if I_PRESS_COUNT >= I_PRESS_THRESHOLD:
                force_press_y()
        return

    # --- 短按 ---
    log(f"触发按键：{key}，共{click_times}次", "success")
    for i in range(click_times):
        if stop_event.is_set():
            break
        pyautogui.press(key)
        if i < click_times - 1:
            time.sleep(click_interval)


# ====================== 检测线程 ======================
def detection_worker():
    global is_running, loaded_templates
    sct = None
    try:
        # 每个检测线程独立创建 mss 实例，避免跨线程报错
        sct = mss.mss()
        monitor = {
            "top": DETECT_AREA[1],
            "left": DETECT_AREA[0],
            "width": DETECT_AREA[2] - DETECT_AREA[0],
            "height": DETECT_AREA[3] - DETECT_AREA[1],
        }
        grab = make_grab(sct, monitor)

        config = SCRIPT_CONFIGS[current_script]
        if not os.path.exists(config["template_dir"]):
            log(f"模板文件夹不存在：{config['template_dir']}", "error")
            return

        loaded_templates = load_templates(config["pattern_config"])
        if not loaded_templates:
            log("没有成功加载任何模板图片，请检查模板文件夹", "error")
            return

        log(f"初始化完成，当前脚本：{current_script}", "success")
        log(f"成功加载 {len(loaded_templates)} 张模板（彩色匹配模式）", "success")
        log(f"检测区域：{DETECT_AREA}，缩放比例：{SCALE_FACTOR}", "info")

        t0 = time.time()
        find_matched_pattern(grab())
        log(f"单次检测耗时：约{(time.time() - t0) * 1000:.1f}ms", "info")
        log("开始运行检测... 点击停止按钮结束", "success")

        while not stop_event.is_set():
            matched = find_matched_pattern(grab())
            if matched and not stop_event.is_set():
                log(f"检测到匹配：{matched['template_path']}", "accent")
                trigger_action(matched, grab)
                time.sleep(0.3)
            time.sleep(DETECT_INTERVAL)

    except Exception as e:
        log(f"运行出错：{e}", "error")
        import traceback
        log(traceback.format_exc(), "error")
    finally:
        if sct is not None:
            try:
                sct.close()
            except Exception:
                pass
        is_running = False
        log("检测已停止", "warn")


# ====================== GUI ======================
class AutoKeyGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("图像识别自动按键工具")
        self.root.geometry("720x540")
        self.root.configure(bg=COLOR_BG)
        self.root.resizable(True, True)

        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("TFrame", background=COLOR_BG)
        self.style.configure("TLabel", background=COLOR_BG, foreground=COLOR_TEXT, font=("微软雅黑", 10))
        self.style.configure("Title.TLabel", background=COLOR_BG, foreground=COLOR_ACCENT, font=("微软雅黑", 16, "bold"))

        self._build_ui()
        self._poll_log()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self):
        # ---- 顶部标题 ----
        top = ttk.Frame(self.root, padding=15)
        top.pack(fill=tk.X)
        ttk.Label(top, text="图像识别自动按键工具", style="Title.TLabel").pack(side=tk.LEFT)

        # ---- 控制栏：状态 | 脚本下拉框 | 计数 | 开始/停止 ----
        bar = ttk.Frame(self.root, padding=(15, 0, 15, 10))
        bar.pack(fill=tk.X)

        self.status_label = tk.Label(bar, text="● 已停止", bg=COLOR_PANEL, fg=COLOR_LOG_ERROR,
                                     font=("微软雅黑", 11, "bold"), padx=15, pady=8, relief=tk.FLAT)
        self.status_label.pack(side=tk.LEFT)

        # 脚本选择下拉框
        tk.Label(bar, text="脚本:", bg=COLOR_PANEL, fg=COLOR_TEXT,
                 font=("微软雅黑", 10, "bold"), padx=8, pady=8).pack(side=tk.LEFT)
        self.script_var = tk.StringVar(value=current_script)
        self.script_combo = ttk.Combobox(bar, textvariable=self.script_var, values=list(SCRIPT_CONFIGS.keys()),
                                         state="readonly", width=10, font=("微软雅黑", 10))
        self.script_combo.pack(side=tk.LEFT, padx=5)
        self.script_combo.bind("<<ComboboxSelected>>", self._on_script_selected)

        self.count_label = tk.Label(bar, text="触发: 0", bg=COLOR_PANEL, fg=COLOR_ACCENT,
                                    font=("微软雅黑", 10), padx=15, pady=8)
        self.count_label.pack(side=tk.LEFT, padx=5)

        self.start_btn = tk.Button(bar, text="▶ 开始运行", bg=COLOR_BTN, fg=COLOR_TEXT,
                                  font=("微软雅黑", 11, "bold"), relief=tk.FLAT, padx=20, pady=8,
                                  command=self._toggle, cursor="hand2")
        self.start_btn.pack(side=tk.RIGHT)
        self.start_btn.bind("<Enter>", lambda e: self.start_btn.config(
            bg=COLOR_BTN_HOVER if not is_running else COLOR_BTN_RUN_HOVER))
        self.start_btn.bind("<Leave>", lambda e: self.start_btn.config(
            bg=COLOR_BTN if not is_running else COLOR_BTN_RUN))

        # ---- 日志区 ----
        log_frame = ttk.Frame(self.root, padding=(15, 0, 15, 15))
        log_frame.pack(fill=tk.BOTH, expand=True)

        self.log_text = scrolledtext.ScrolledText(log_frame, bg=COLOR_PANEL, fg=COLOR_TEXT,
                                                  font=("Consolas", 10), relief=tk.FLAT, padx=10, pady=10,
                                                  insertbackground=COLOR_TEXT)
        self.log_text.pack(fill=tk.BOTH, expand=True)
        self.log_text.config(state=tk.DISABLED)
        for tag, color in [("info", COLOR_LOG_INFO), ("success", COLOR_LOG_SUCCESS),
                           ("warn", COLOR_LOG_WARN), ("error", COLOR_LOG_ERROR), ("accent", COLOR_ACCENT)]:
            self.log_text.tag_config(tag, foreground=color)

        self._add_log("=" * 50, "accent")
        self._add_log("  图像识别自动按键工具 已启动", "success")
        self._add_log(f"  当前脚本：{current_script}", "info")
        self._add_log("  可通过下拉框手动切换脚本，或自动识别切换图片", "info")
        self._add_log("=" * 50, "accent")

    # ---- 日志 ----
    def _add_log(self, msg, level="info"):
        self.log_text.config(state=tk.NORMAL)
        self.log_text.insert(tk.END, msg + "\n", level)
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)

    def _poll_log(self):
        while not log_queue.empty():
            self._add_log(*log_queue.get())
        self.status_label.config(
            text="● 运行中" if is_running else "● 已停止",
            fg=COLOR_LOG_SUCCESS if is_running else COLOR_LOG_ERROR)
        self.start_btn.config(
            text="■ 停止运行" if is_running else "▶ 开始运行",
            bg=COLOR_BTN_RUN if is_running else COLOR_BTN)
        self.count_label.config(text=f"触发: {trigger_count}")
        self.root.after(50, self._poll_log)

    # ---- 按钮回调 ----
    def _toggle(self):
        global is_running, trigger_count, I_PRESS_COUNT, TARGET34_ESC_COUNT
        if is_running:
            stop_event.set()
            self._add_log("正在停止检测...", "warn")
        else:
            trigger_count = I_PRESS_COUNT = TARGET34_ESC_COUNT = 0
            stop_event.clear()
            is_running = True
            threading.Thread(target=detection_worker, daemon=True).start()

    def _on_script_selected(self, event=None):
        """用户从下拉框手动切换脚本"""
        global current_script, loaded_templates
        target = self.script_var.get()
        if target == current_script:
            return
        if is_running:
            switch_script(target, manual=True)
        else:
            old = current_script
            current_script = target
            loaded_templates = []
            log(f"脚本已切换：{old} -> {target}（未运行，配置已就绪）", "info")

    def _on_close(self):
        stop_event.set()
        time.sleep(0.2)
        self.root.destroy()


def main():
    root = tk.Tk()
    AutoKeyGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
