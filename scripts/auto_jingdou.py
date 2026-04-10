#!/usr/bin/env python3
# 京东赚京豆自动任务脚本 - 供openclaw定时调用
import os
import sys
import json
import time
from datetime import datetime
from skill_jingdou import JingdouSkill

class AutoJingdou:
    """京东赚京豆自动任务类"""
    
    def __init__(self):
        self.skill = JingdouSkill()
        self.log_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../logs/auto_jingdou.log")
        self.result_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../logs/last_result.json")
        
        # 确保日志目录存在
        os.makedirs(os.path.dirname(self.log_file), exist_ok=True)
    
    def log(self, message, level="INFO"):
        """记录日志"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_message = f"[{timestamp}] [{level}] {message}"
        print(log_message)
        
        # 写入日志文件
        try:
            with open(self.log_file, "a", encoding="utf-8") as f:
                f.write(log_message + "\n")
        except Exception as e:
            print(f"写入日志文件失败: {e}")
    
    def save_result(self, result):
        """保存任务执行结果"""
        try:
            # 添加执行时间
            result['execute_time'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            with open(self.result_file, "w", encoding="utf-8") as f:
                json.dump(result, f, ensure_ascii=False, indent=2)
            
            self.log(f"任务结果已保存到: {self.result_file}")
        except Exception as e:
            self.log(f"保存任务结果失败: {e}", "ERROR")
    
    def run(self):
        """执行自动任务"""
        self.log("=" * 50)
        self.log("开始执行京东赚京豆自动任务")
        self.log("=" * 50)
        
        start_time = time.time()
        
        try:
            # 执行任务（使用新的任务配置系统）
            success = self.skill.run_tasks_by_config()
            
            # 构建结果
            result = {
                'success': success,
                'message': '任务执行完成' if success else '任务执行失败',
                'tasks': {}
            }
            
            # 计算执行时间
            execute_time = time.time() - start_time
            result['execute_duration'] = f"{execute_time:.2f}秒"
            
            # 记录结果
            self.log("-" * 50)
            if result['success']:
                self.log(f"✅ 任务执行成功！{result['message']}")
                self.log(f"📊 任务详情: {result['tasks']}")
            else:
                self.log(f"❌ 任务执行失败: {result['message']}", "ERROR")
            
            self.log(f"⏱️ 执行时间: {result['execute_duration']}")
            self.log("-" * 50)
            
            # 保存结果
            self.save_result(result)
            
            return result
            
        except Exception as e:
            error_message = f"执行任务时发生异常: {e}"
            self.log(error_message, "ERROR")
            
            result = {
                'success': False,
                'message': error_message,
                'tasks': {},
                'execute_time': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'execute_duration': f"{time.time() - start_time:.2f}秒"
            }
            
            self.save_result(result)
            return result

def main():
    """主函数 - 供openclaw调用"""
    auto_jingdou = AutoJingdou()
    result = auto_jingdou.run()
    
    # 返回结果供openclaw处理
    return result

if __name__ == "__main__":
    result = main()
    
    # 根据结果设置退出码
    if result['success']:
        sys.exit(0)
    else:
        sys.exit(1)
