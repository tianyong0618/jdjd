#!/usr/bin/env python3
# 京东赚京豆Skill测试脚本

from skill_jingdou import run_jingdou

if __name__ == "__main__":
    print("测试京东赚京豆Skill...")
    print("=" * 50)
    
    try:
        result = run_jingdou()
        print("\n测试结果:")
        print(f"成功: {result['success']}")
        print(f"消息: {result['message']}")
        print(f"任务执行情况: {result['tasks']}")
        
        if result['success']:
            print("\n✅ 测试通过！京东赚京豆Skill基本功能正常")
        else:
            print("\n❌ 测试失败！京东赚京豆Skill存在问题")
            print(f"失败原因: {result['message']}")
            
    except Exception as e:
        print(f"\n❌ 测试异常: {e}")
    
    print("=" * 50)
    print("测试完成")