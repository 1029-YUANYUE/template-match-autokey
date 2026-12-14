#!/bin/bash

echo "========================================"
echo "  图像识别自动按键脚本 - 启动器"
echo "========================================"
echo ""

# 检查 Python 是否安装
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未检测到 Python3，请先安装 Python 3.7 或更高版本"
    exit 1
fi

echo "[信息] 检测到 Python 环境"
python3 --version
echo ""

# 检查依赖是否安装
echo "[信息] 检查依赖库..."
if ! python3 -c "import cv2, pyautogui, numpy, mss" &> /dev/null; then
    echo "[警告] 检测到缺少依赖库，正在自动安装..."
    echo ""
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo ""
        echo "[错误] 依赖安装失败，请手动执行：pip3 install -r requirements.txt"
        exit 1
    fi
    echo ""
    echo "[成功] 依赖安装完成！"
    echo ""
else
    echo "[成功] 所有依赖库已安装"
    echo ""
fi

# 检查 templates 文件夹
if [ ! -d "templates" ]; then
    echo "[警告] templates 文件夹不存在，正在创建..."
    mkdir templates
    echo "[提示] 请将模板图片放入 templates 文件夹后重新运行"
    exit 0
fi

echo "[信息] 正在启动程序..."
echo ""
echo "========================================"
echo ""

python3 main.py

echo ""
echo "========================================"
echo "程序已退出"
