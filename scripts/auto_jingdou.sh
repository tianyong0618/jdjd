#!/bin/bash
# 京豆自动领取 - 完整流程

ADB=~/Library/Android/sdk/platform-tools/adb
EMULATOR=emulator-5554
SCREENSHOT_DIR=/Users/tianyong/skills/jdjd/screenshots
LOG_FILE=/Users/tianyong/skills/jdjd/logs/auto_run.log

# 日志函数
log() {
    echo "[$(date '+%H:%M:%S')] $1" | tee -a "$LOG_FILE"
}

# 截图函数
screenshot() {
    local name=$1
    $ADB -s $EMULATOR shell screencap -p /sdcard/$name.png
    $ADB -s $EMULATOR pull /sdcard/$name.png "$SCREENSHOT_DIR/$name.png" 2>/dev/null
    log "📸 截图: $name.png"
}

# 点击函数
tap() {
    local x=$1
    local y=$2
    $ADB -s $EMULATOR shell input tap $x $y
    log "👆 点击坐标: ($x, $y)"
}

# 等待
wait_secs() {
    sleep $1
    log "⏳ 等待 $1 秒"
}

# 主流程
main() {
    log "========== 京豆自动领取开始 =========="
    
    # 1. 停止并重启京东
    log "1. 重启京东应用..."
    $ADB -s $EMULATOR shell am force-stop com.jingdong.app.mall
    wait_secs 2
    $ADB -s $EMULATOR shell monkey -p com.jingdong.app.mall -c android.intent.category.LAUNCHER 1
    wait_secs 10
    
    screenshot "01_homepage"
    
    # 2. 点击"我的"标签 (使用配置坐标)
    log "2. 导航到'我的'页面..."
    tap 1000 2250
    wait_secs 4
    
    screenshot "02_my_page"
    
    # 3. 查找并点击京豆入口
    log "3. 查找京豆入口..."
    
    # 尝试方案1: 通过坐标点击（配置的京豆入口）
    tap 550 850
    wait_secs 4
    
    screenshot "03_jingdou_page_after_tap"
    
    # 4. 验证是否进入京豆页面
    log "4. 验证京豆页面..."
    
    # 导出版本信息
    $ADB -s $EMULATOR shell dumpsys activity activities | grep "mResumedActivity" > /tmp/current_activity.txt 2>&1
    if grep -q "com.jingdong.app.mall" /tmp/current_activity.txt; then
        log "✅ 应用仍在运行"
    fi
    
    # 5. 执行签到
    log "5. 执行签到操作..."
    
    # 尝试点击签到按钮 - 使用多个可能的坐标
    # 方案A: 点击顶部京豆区域 (y=300附近)
    tap 720 300
    wait_secs 3
    
    screenshot "04_after_top_tap"
    
    # 方案B: 查找并点击包含"签到"的按钮
    # 这里我们尝试几个常见位置
    local signin_positions=(
        "720 600"   # 中部
        "720 900"   # 下部
        "720 1200"  # 底部
    )
    
    for pos in "${signin_positions[@]}"; do
        read x y <<< "$pos"
        log "尝试点击位置 ($x, $y)"
        tap $x $y
        wait_secs 2
        
        # 检查是否有"签到成功"或"已签到"的文字
        screenshot "check_${x}_${y}"
    done
    
    # 6. 检查结果
    log "6. 检查签到结果..."
    
    # 导出当前页面文本（简化版）
    $ADB -s $EMULATOR shell uiautomator dump /sdcard/window_dump.xml 2>&1 | grep -v "UI hierch" > /dev/null
    if [ -f /tmp/window_dump.xml ]; then
        $ADB -s $EMULATOR pull /sdcard/window_dump.xml /tmp/window_dump_new.xml 2>/dev/null
        if [ -f /tmp/window_dump_new.xml ]; then
            # 检查关键文字
            if grep -q "签到成功\|已签到\|领取成功" /tmp/window_dump_new.xml; then
                log "✅✅✅ 签到成功！检测到成功标志！"
                echo "SUCCESS" > /tmp/jingdou_result.txt
            else
                log "⚠️  未检测到成功标志，可能是未签到或需要其他操作"
                grep -E "text=\".{2,10}\"" /tmp/window_dump_new.xml | grep -i "签到\|京豆\|领取" | head -10 | tee -a "$LOG_FILE"
            fi
        fi
    fi
    
    log "========== 流程结束 =========="
    
    if [ -f /tmp/jingdou_result.txt ] && [ "$(cat /tmp/jingdou_result.txt)" = "SUCCESS" ]; then
        log "🎉 大功告成！京豆领取成功！"
        exit 0
    else
        log "❌ 本次未能成功领取京豆，可能需要调整策略"
        exit 1
    fi
}

# 运行主流程
main
