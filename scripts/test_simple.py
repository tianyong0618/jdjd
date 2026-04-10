#!/usr/bin/env python3
# 简化的京东签到测试 - 带详细输出
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from skill_jingdou import JingdouSkill

# 创建技能实例
skill = JingdouSkill()

print("=" * 50)
print("开始测试首页签到任务")
print("=" * 50)

# 直接测试
result = skill.run_home_signin()

print("\n" + "=" * 50)
print(f"签到结果: {result}")
print("=" * 50)

# 检查任务状态
task = skill.get_task_by_id("signin")
if task:
    print(f"任务状态: last_success_time = {task.get('last_success_time', 'None')}")
else:
    print("任务未找到")
