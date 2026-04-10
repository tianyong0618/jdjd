#!/usr/bin/env python3
# 最终验证 - 包含完整流程

import sys
import os
sys.path.insert(0, '/Users/tianyong/skills/jdjd/scripts')

from skill_jingdou import JingdouSkill
import time

def final_challenge():
    """最终挑战：领到京豆"""
    print("=" * 70)
    print("🏆 最终挑战：自动化领取京豆")
    print("=" * 70)
    
    skill = JingdouSkill()
    
    # 清理京东
    print("\n[1] 清理并重启京东...")
    skill.execute_adb_command(['shell', 'am', 'force-stop', 'com.jingdong.app.mall'])
    time.sleep(2)
    if not skill.start_jingdong():
        print("❌ 启动京东失败")
        return False
    time.sleep(12)
    
    # 导航到京豆页面
    print("[2] 导航到京豆页面...")
    if not skill.navigate_to_jingdou():
        print("❌ 导航失败")
        return False
    time.sleep(5)
    
    # 执行签到（抽奖）
    print("[3] 执行签到抽奖...")
    result = skill.run_signin()
    
    # 检查京豆余额
    print("[4] 检查京豆余额...")
    # 返回"我的"页面查看余额
    skill.execute_adb_command(['shell', 'input', 'keyevent', '4'])
    time.sleep(3)
    skill.execute_adb_command(['shell', 'input', 'keyevent', '4'])
    time.sleep(3)
    
    # dump UI查找京豆数量
    skill.dump_ui_hierarchy(force_refresh=True)
    xml_path = os.path.join(skill.screenshot_dir, "window_dump.xml")
    skill.pull_file("/sdcard/window_dump.xml", xml_path, force_refresh=True)
    with open(xml_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # 查找"京豆"余额
    import re
    match = re.search(r'content-desc="(\d+)京豆"', content)
    if match:
        beans = match.group(1)
        print(f"\n💰 当前京豆余额: {beans}")
    else:
        print("\n💰 未找到京豆余额显示")
    
    print("\n" + "=" * 70)
    if result:
        print("✅✅✅ 签到流程执行成功！")
    else:
        print("❌ 签到流程失败")
    print("=" * 70)
    
    return result

if __name__ == "__main__":
    ok = final_challenge()
    sys.exit(0 if ok else 1)
