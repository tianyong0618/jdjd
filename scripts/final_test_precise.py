#!/usr/bin/env python3
# 最终测试版 - 使用精确坐标

import sys
import os
import time
import re

sys.path.insert(0, '/Users/tianyong/skills/jdjd/scripts')

# 直接导入原来的Skill类
from skill_jingdou import JingdouSkill

def final_test():
    """最终测试 - 必须成功"""
    print("=" * 70)
    print(" FINAL TEST - 精确坐标版")
    print("=" * 70)
    
    skill = JingdouSkill()
    
    # 0. 清理环境
    print("\n[0] 清理京东进程...")
    skill.execute_adb_command(['shell', 'am', 'force-stop', 'com.jingdong.app.mall'])
    time.sleep(2)
    
    # 1. 启动京东
    print("[1] 启动京东...")
    skill.start_jingdong()
    time.sleep(12)
    
    # 2. 导航到"我的" - 使用精确坐标
    print("[2] 点击'我的'标签 (1296, 2388)...")
    skill.click_coordinate(1296, 2388)
    time.sleep(5)
    
    # 3. 点击京豆入口 - 使用配置坐标
    print("[3] 点击京豆入口 (550, 850)...")
    skill.click_coordinate(550, 850)
    time.sleep(5)
    
    # 4. 验证是否在京豆页面
    print("[4] 验证京豆页面...")
    skill.dump_ui_hierarchy(force_refresh=True)
    xml_path = os.path.join(skill.screenshot_dir, "window_dump.xml")
    skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
    with open(xml_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 检查京豆页面标识
    jingdou_indicators = ['京豆', '签到', '签到领豆', '领京豆', '我的京豆', '赚京豆']
    found_jingdou = any(ind in content for ind in jingdou_indicators)
    
    if found_jingdou:
        print("   ✅ 确认在京豆页面")
    else:
        print("   ⚠️  未检测到京豆页面标识，继续尝试...")
        # 尝试再点一次京豆入口附近
        skill.click_coordinate(550, 850)
        time.sleep(3)
        skill.dump_ui_hierarchy(force_refresh=True)
        skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
        with open(xml_path, 'r', encoding='utf-8') as f:
            content = f.read()
        if any(ind in content for ind in jingdou_indicators):
            print("   ✅ 第二次点击后确认在京豆页面")
        else:
            print("   ❌ 仍无法确认，可能不在京豆页面")
    
    # 5. 执行签到
    print("[5] 执行签到（多位置尝试）...")
    signin_positions = [
        (720, 300),   # 顶部
        (720, 600),   # 中上
        (720, 900),   # 中下
        (550, 850),   # 入口附近（可能签到按钮在这里）
        (360, 600),   # 左中
    ]
    
    signin_success = False
    for idx, (x, y) in enumerate(signin_positions):
        print(f"\n   尝试签到位置 {idx+1}/{len(signin_positions)}: ({x}, {y})")
        skill.click_coordinate(x, y)
        time.sleep(3)
        
        # 截图
        skill.take_screenshot(f"signin_try_{x}_{y}.png")
        
        # 检查是否有签到成功标识
        skill.dump_ui_hierarchy(force_refresh=True)
        skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
        with open(xml_path, 'r', encoding='utf-8') as f:
            new_content = f.read()
        
        # 检查成功文字
        success_patterns = [
            'text="签到成功"',
            'text="已签到"',
            'text="今日已签"',
            'text="领取成功"',
            r'text="\d+京豆"'
        ]
        
        for pattern in success_patterns:
            if re.search(pattern, new_content):
                print(f"   🎉🎉🎉 发现成功标识: {pattern}")
                signin_success = True
                break
        
        if signin_success:
            break
    
    # 6. 最终验证
    print("\n[6] 最终验证...")
    time.sleep(2)
    skill.dump_ui_hierarchy(force_refresh=True)
    skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
    with open(xml_path, 'r', encoding='utf-8') as f:
        final_content = f.read()
    
    if 'text="已签到"' in final_content or 'text="今日已签"' in final_content:
        print("   ✅ 确认已签到")
        signin_success = True
    
    print("\n" + "=" * 70)
    if signin_success:
        print(" ✅✅✅ 签到成功！测试通过！")
    else:
        print(" ❌ 签到失败，需要进一步调整")
    print("=" * 70)
    
    return signin_success

if __name__ == "__main__":
    try:
        success = final_test()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"测试异常: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
