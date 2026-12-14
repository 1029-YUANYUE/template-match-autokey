"""
环境检测脚本 - 快速检查运行环境是否正常
"""
import sys
import os

print("=" * 50)
print("  环境检测工具")
print("=" * 50)
print()

# 1. 检查 Python 版本
print(f"[1/5] Python 版本: {sys.version}")
if sys.version_info < (3, 7):
    print("    ❌ Python 版本过低，需要 3.7 或更高")
else:
    print("    ✅ 版本符合要求")
print()

# 2. 检查依赖库
print("[2/5] 检查依赖库...")
deps = [
    ("cv2", "opencv-python"),
    ("pyautogui", "pyautogui"),
    ("numpy", "numpy"),
    ("mss", "mss"),
]

missing = []
for module, package in deps:
    try:
        __import__(module)
        print(f"    ✅ {package}")
    except ImportError:
        print(f"    ❌ {package} 未安装")
        missing.append(package)

print()
if missing:
    print(f"⚠️  缺少 {len(missing)} 个依赖库")
    print()
    print("请运行以下命令安装：")
    print(f"pip install {' '.join(missing)}")
    print()
    print("如果网络不好，可以使用国内镜像：")
    print(f"pip install {' '.join(missing)} -i https://pypi.tuna.tsinghua.edu.cn/simple")
    print()
    input("按回车键退出...")
    sys.exit(1)

# 3. 检查 templates 文件夹
print("[3/5] 检查 templates 文件夹...")
template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")
if os.path.exists(template_dir):
    print(f"    ✅ 文件夹存在: {template_dir}")
    files = [f for f in os.listdir(template_dir) if f.endswith('.png')]
    print(f"    📷 找到 {len(files)} 张 PNG 图片")
    if files:
        print(f"    前5张: {', '.join(files[:5])}")
else:
    print(f"    ❌ 文件夹不存在: {template_dir}")
    print("    请创建 templates 文件夹并放入模板图片")
print()

# 4. 测试截图功能
print("[4/5] 测试截图功能...")
try:
    import mss
    import numpy as np
    with mss.mss() as sct:
        monitor = {"top": 0, "left": 0, "width": 100, "height": 100}
        img = np.array(sct.grab(monitor))
        print(f"    ✅ 截图成功，尺寸: {img.shape}")
except Exception as e:
    print(f"    ⚠️  截图测试失败: {e}")
    print("    （如果在无图形界面环境运行是正常的）")
print()

# 5. 测试 OpenCV
print("[5/5] 测试 OpenCV...")
try:
    import cv2
    import numpy as np
    test_img = np.zeros((100, 100), dtype=np.uint8)
    res = cv2.matchTemplate(test_img, test_img, cv2.TM_CCOEFF_NORMED)
    print(f"    ✅ OpenCV 模板匹配正常")
except Exception as e:
    print(f"    ❌ OpenCV 测试失败: {e}")
print()

print("=" * 50)
print("  ✅ 环境检测完成")
print("=" * 50)
print()
print("如果所有检查都通过，但程序仍无法运行，")
print("请检查模板图片是否正确放入 templates 文件夹")
print()
input("按回车键退出...")
