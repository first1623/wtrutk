#!/usr/bin/env python
"""深层语义理解智能体 - 快速调用脚本

最简单的方式调用智能体进行分析。
"""

import sys
import os

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 尝试导入智能体
try:
    from deep_semantic_agent import DeepSemanticAgent
    print("✅ 导入智能体成功")
except ImportError as e:
    print(f"❌ 导入失败: {e}")
    print("请确保 deep_semantic_agent.py 在同一目录下")
    sys.exit(1)


def get_api_key():
    """获取API密钥"""
    # 1. 尝试环境变量
    api_key = os.getenv("TOKEN_AFFINITY_API_KEY")
    
    if api_key:
        return api_key
    
    # 2. 尝试配置文件
    config_file = os.path.join(os.path.dirname(__file__), "config.json")
    if os.path.exists(config_file):
        try:
            import json
            with open(config_file, 'r', encoding='utf-8') as f:
                config = json.load(f)
                api_key = config.get('api_key')
                if api_key:
                    return api_key
        except:
            pass
    
    # 3. 使用演示密钥
    demo_key = "sk-your-key-here"
    print("⚠️  使用演示API密钥（请设置环境变量 TOKEN_AFFINITY_API_KEY）")
    return demo_key


def quick_analyze(text=None):
    """
    快速分析文本
    
    使用方式：
    1. 作为函数调用: quick_analyze("你的文本")
    2. 命令行直接运行: python quick_analyze.py "你的文本"
    """
    
    # 如果没有提供文本，尝试从命令行参数获取
    if text is None:
        if len(sys.argv) > 1:
            text = ' '.join(sys.argv[1:])
        else:
            # 交互式输入
            print("\n🧠 深层语义理解智能体")
            print("=" * 50)
            text = input("请输入要分析的文本: ").strip()
            
            if not text:
                print("❌ 请输入文本")
                return None
    
    # 获取API密钥并创建智能体
    api_key = get_api_key()
    agent = DeepSemanticAgent(api_key)
    
    print(f"\n📝 分析文本 ({len(text)}字符):")
    print("-" * 50)
    print(text[:200] + "..." if len(text) > 200 else text)
    print("-" * 50)
    print("🔍 分析中...")
    
    try:
        result = agent.analyze(text)
        return result
    except Exception as e:
        error_msg = f"分析失败: {str(e)}"
        print(f"❌ {error_msg}")
        return error_msg


def analyze_and_display(text=None):
    """分析并显示结果"""
    result = quick_analyze(text)
    
    if result:
        print("\n" + "=" * 60)
        print("📊 深层语义分析结果")
        print("=" * 60)
        print(result)
        print("=" * 60)
        
        # 询问是否保存
        save = input("\n💾 是否保存结果到文件? (y/n): ").lower()
        if save in ['y', 'yes']:
            filename = input("文件名 (默认: analysis_report.md): ").strip()
            if not filename:
                filename = "analysis_report.md"
            
            try:
                import datetime
                timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
                if not filename.endswith('.md'):
                    filename = f"{filename}_{timestamp}.md"
                
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(f"# 深层语义分析报告\n\n")
                    f.write(f"生成时间: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
                    f.write("---\n\n")
                    f.write(result)
                
                print(f"✅ 结果已保存到: {filename}")
            except Exception as e:
                print(f"❌ 保存失败: {str(e)}")
    
    return result


def batch_analyze(texts):
    """批量分析多个文本"""
    api_key = get_api_key()
    agent = DeepSemanticAgent(api_key)
    
    print(f"📚 批量分析 {len(texts)} 个文本")
    
    results = []
    for i, text in enumerate(texts, 1):
        print(f"\n[{i}/{len(texts)}] 分析中...")
        try:
            result = agent.analyze(text)
            results.append(result)
            print(f"✅ 完成")
        except Exception as e:
            error_msg = f"❌ 分析失败: {str(e)}"
            results.append(error_msg)
            print(error_msg)
    
    return results


if __name__ == "__main__":
    # 如果直接运行脚本
    if len(sys.argv) > 1:
        # 命令行参数模式
        analyze_and_display()
    else:
        # 显示使用说明
        print("""
🧠 深层语义理解智能体 - 快速调用

使用方式：
1. 命令行直接分析: python quick_analyze.py "你的文本"
2. 交互模式: python quick_analyze.py
3. 批量分析: python quick_analyze.py --file input.txt

快速开始：
  设置API密钥: set TOKEN_AFFINITY_API_KEY=your_key
  分析文本: python quick_analyze.py "输入你的文本"
        """)
        
        # 进入交互模式
        analyze_and_display()