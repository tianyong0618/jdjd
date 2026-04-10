#!/usr/bin/env python3
# 快速验证 - 只测试签到

import sys
import os
sys.path.insert(0, '/Users/tianyong/skills/jdjd/scripts')

from skill_jingdou import JingdouSkill
import time

def quick_verify():
    print("=== 快速验证签到流程 ===")
    skill = JingdouSkill()
    
    # 清理京东
    print("1. 清理京东进程...")
    skill.execute_adb_command(['shell', 'am', 'force-stop', 'com.jingdong.app.mall'])
    time.sleep(2)
    
    # 启动
    print("2. 启动京东...")
    if not skill.start_jingdong():
        print("启动失败")
        return False
    time.sleep(12)
    
    # 导航到京豆
    print("3. 导航到京豆页面...")
    if not skill.navigate_to_jingdou():
        print("导航失败")
        return False
    time.sleep(5)
    
    # 执行签到
    print("4. 执行签到...")
    result = skill.run_signin()
    
    print("\n" + "=" * 60)
    if result:
        print("✅✅✅ 签到成功！流程验证通过！")
    else:
        print("❌ 签到失败，请检查日志")
    print("=" * 60)
    
    return result

if __name__ == "__main__":
    ok = quick_verify()
    sys.exit(0 if ok else 1)
