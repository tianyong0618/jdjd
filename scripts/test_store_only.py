#!/usr/bin/env python3
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from skill_jingdou import JingdouSkill

skill = JingdouSkill()
skill.log_level = 'info'

print("=" * 50)
print("单独测试进店领豆任务")
print("=" * 50)

result = skill.run_store_signin()
print("\n结果:", result)
