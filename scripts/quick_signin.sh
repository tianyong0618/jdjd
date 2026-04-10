#!/bin/bash
# 极简签到测试 - 假设已在京豆页面

ADB=~/Library/Android/sdk/platform-tools/adb
EMULATOR=emulator-5554

echo "=== 开始签到测试 ==="

# 签到按钮常见位置
signin_spots=(
  "720 300"   # 顶部
  "720 600"   # 中上
  "720 900"   # 中下
  "360 600"   # 左中
  "1080 600"  # 右中
)

for spot in "${signin_spots[@]}"; do
  read x y <<< "$spot"
  echo "尝试签到位置 ($x, $y)"
  $ADB -s $EMULATOR shell input tap $x $y
  sleep 3
  
  # 截图
  $ADB -s $EMULATOR shell screencap -p /sdcard/signin_${x}_${y}.png
  $ADB -s $EMULATOR pull /sdcard/signin_${x}_${y}.png /tmp/signin_${x}_${y}.png 2>/dev/null
done

echo "签到测试完成，检查signin_*.png看是否有签到成功提示"
