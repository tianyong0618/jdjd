#!/usr/bin/env python3
# 极简测试 - 逐步执行

import sys
import os
import time

sys.path.insert(0, '/Users/tianyong/skills/jdjd/scripts')

from skill_jingdou import JingdouSkill

def test_step_by_step():
    """逐步测试"""
    print("=" * 60)
    print("1. 初始化Skill...")
    skill = JingdouSkill()
    
    print("\n2. 检查模拟器...")
    if not skill.check_emulator_status():
        print("模拟器未运行，尝试启动...")
        skill.start_emulator()
        time.sleep(10)
    
    print("\n3. 启动京东...")
    skill.start_jingdong()
    time.sleep(5)
    
    print("\n4. 导航到京豆页面...")
    result = skill.navigate_to_jingdou()
    print(f"导航结果: {result}")
    
    time.sleep(3)
    
    print("\n5. 执行签到...")
    signin_result = skill.run_signin()
    print(f"签到结果: {signin_result}")
    
    print("\n" + "=" * 60)
    print("测试完成")
    print("=" * 60)

if __name__ == "__main__":
    test_step_by_step()
