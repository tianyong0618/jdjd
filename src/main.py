import os
import sys

# 确定项目根目录
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 添加项目根目录到Python路径
sys.path.insert(0, project_root)

# 尝试导入模块
try:
    from src.core.service import JingdouService
except ImportError:
    # 如果从src目录运行，使用相对导入
    from core.service import JingdouService

def main():
    config_dir = os.path.join(os.path.dirname(__file__), '../config')
    
    service = JingdouService(config_dir)
    
    result = service.run()
    
    print(f"执行结果: {'成功' if result['success'] else '失败'}")
    print(f"消息: {result['message']}")
    
    if 'results' in result:
        print("\n任务执行详情:")
        for task_result in result['results']:
            status = '成功' if task_result['success'] else '失败'
            print(f"- {task_result['task_id']}: {status} - {task_result['message']}")

if __name__ == "__main__":
    main()