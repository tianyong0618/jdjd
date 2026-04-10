#!/bin/bash
# 快速验证领豆流程

ADB=~/Library/Android/sdk/platform-tools/adb
EMUL=emulator-5554

echo "=== 快速验证领豆 ==="

# 1. 清理并启动京东
$ADB -s $EMUL shell am force-stop com.jingdong.app.mall
sleep 2
$ADB -s $EMUL shell monkey -p com.jingdong.app.mall -c android.intent.category.LAUNCHER 1
sleep 12
echo "✅ 京东已启动"

# 2. 点击"我的"标签
$ADB -s $EMUL shell input tap 1296 2388
sleep 5
echo "✅ 已进入'我的'页面"

# 3. 点击京豆Tab (含41京豆)
$ADB -s $EMUL shell input tap 386 655
sleep 5
echo "✅ 已进入京豆页面"

# 4. 点击签到按钮("今天")
$ADB -s $EMUL shell input tap 1229 719
sleep 5
echo "✅ 已点击签到"

# 5. 截图并检查
$ADB -s $EMUL shell screencap -p /sdcard/final_test.png
$ADB -s $EMUL pull /sdcard/final_test.png /tmp/final_test.png
echo "📸 结果截图已保存: /tmp/final_test.png"

# 6. 尝试获取京豆余额
$ADB -s $EMUL shell uiautomator dump /sdcard/final.xml 2>/dev/null
$ADB -s $EMUL pull /sdcard/final.xml /tmp/final.xml 2>/dev/null
if [ -f /tmp/final.xml ]; then
    beans=$(grep -o 'content-desc="[0-9]\+京豆"' /tmp/final.xml | head -1 | grep -o '[0-9]\+')
    if [ -n "$beans" ]; then
        echo "💰 京豆余额显示: ${beans}京豆"
    else
        echo "⚠️  未找到京豆余额"
    fi
else
    echo "⚠️  无法获取UI层级"
fi

echo "=== 验证完成 ==="
