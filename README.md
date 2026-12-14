# 图像识别自动按键脚本

基于 OpenCV 模板匹配的自动化按键工具，通过识别屏幕上的特定图案自动触发键盘操作。

## 功能特点

- 🚀 **高速截图**：使用 mss 库，比 pyautogui 快 5~10 倍
- 🎯 **多模板匹配**：一次截图匹配所有模板，效率更高
- ⚡ **图像降采样**：可调节识别速度与精度的平衡
- ⌨️ **多种按键模式**：支持单键、多键组合、长按等模式
- 📊 **计数机制**：支持特定图案触发次数统计与连锁反应

## 快速开始

### 环境要求

- Python 3.7 或更高版本
- Windows / macOS / Linux

### 一键启动（推荐）

#### Windows 用户
直接双击 `启动.bat` 即可自动检查环境并运行。

#### macOS / Linux 用户
```bash
chmod +x 启动.sh
./启动.sh
```

### 手动安装

1. 安装依赖：
```bash
pip install -r requirements.txt
```

2. 将模板图片放入 `templates` 文件夹

3. 运行程序：
```bash
python main.py
```

## 目录结构

```
auto-key-press/
├── main.py              # 主程序
├── requirements.txt     # 依赖列表
├── 启动.bat             # Windows 一键启动
├── 启动.sh              # Linux/Mac 一键启动
├── README.md            # 使用说明
└── templates/           # 模板图片文件夹
    ├── c5.png
    ├── c3.png
    ├── t4.png
    └── ...
```

## 配置说明

所有配置都在 `main.py` 文件的顶部，可根据需要修改：

### 检测区域
```python
DETECT_AREA = (0, 0, 1000, 700)  # (左, 上, 右, 下)
```

### 降采样比例
```python
SCALE_FACTOR = 0.5  # 0.5 = 缩小一半，速度提升约4倍
# 识别率下降可调回 0.75 或 1.0
```

### 检测间隔
```python
DETECT_INTERVAL = 0.001  # 主循环检测间隔（秒）
```

### 模板配置
每个模板的配置格式：
```python
{
    "template_path": "图片文件名.png",  # 模板图片文件名（放在templates文件夹）
    "key": "y",                          # 触发的按键（可以是字符串或列表）
    "press_time": 0.1,                   # 按键持续时间（秒）
    "thresh": 0.7,                       # 匹配置信度阈值（0~1，越高越严格）
    "click_times": 5,                    # 点击次数
    "click_interval": 0.05               # 每次点击间隔（秒）
}
```

#### 按键类型说明

1. **单键短按**：
```python
{"template_path": "c5.png", "key": "y", "press_time": 0.1, ...}
```

2. **多键组合**（按顺序依次按下）：
```python
{"template_path": "c3.png", "key": ["k", "f", "l"], ...}
```

3. **长按**（press_time > 0.1 时触发）：
```python
{"template_path": "target7.png", "key": "shiftleft", "press_time": 2.75, ...}
```

## 特殊功能

### i 键长按计数
连续长按 `i` 键达到指定次数后，会自动按下 `y` 键：
```python
I_PRESS_THRESHOLD = 3  # 长按3次后触发
```

### target34 计数机制
`target34.png` 触发 `esc` 键达到指定次数后，会自动按下 `F5`：
```python
TARGET34_ESC_THRESHOLD = 10  # 触发10次后按F5
```

## 性能优化建议

1. **调整降采样比例**：识别速度不够快时，降低 `SCALE_FACTOR`（如 0.5 → 0.3）
2. **缩小检测区域**：只检测需要的屏幕区域，修改 `DETECT_AREA`
3. **减少模板数量**：只保留必要的模板图片
4. **调整阈值**：适当降低 `thresh` 可减少匹配计算量

## 常见问题

### Q: 程序启动后没有反应？
A: 检查模板图片是否都放在 `templates` 文件夹中，且文件名与配置一致。

### Q: 识别不准确/误触发？
A: 
- 提高模板的 `thresh` 阈值（如 0.7 → 0.85）
- 提高 `SCALE_FACTOR` 降采样比例（如 0.5 → 0.75）
- 确保模板图片清晰且与屏幕上的图案一致

### Q: 程序运行太慢？
A:
- 降低 `SCALE_FACTOR` 降采样比例
- 缩小 `DETECT_AREA` 检测区域
- 减少模板数量

### Q: 如何停止程序？
A: 按 `Ctrl + C` 即可停止程序。

## 注意事项

⚠️ **使用前请确保：**
1. 模板图片文件名与配置中的 `template_path` 完全一致
2. 所有模板图片都放在 `templates` 文件夹中
3. 检测区域 `DETECT_AREA` 覆盖了目标图案出现的位置
4. 在游戏或应用中使用时，请遵守相关服务条款

## 停止程序

在运行窗口中按 **Ctrl + C** 即可停止程序。
