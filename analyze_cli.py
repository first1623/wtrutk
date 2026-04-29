#!/usr/bin/env python
"""深层语义理解智能体命令行界面

使用方式：
1. 直接分析文件: python analyze_cli.py -f input.txt
2. 交互模式: python analyze_cli.py --interactive
3. 直接分析文本: python analyze_cli.py -t "你的文本"
"""

import argparse
import sys
import os
from pathlib import Path

# 将当前目录添加到Python路径，以便导入本地模块
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from deep_semantic_agent import DeepSemanticAgent
except ImportError:
    print("错误：找不到 deep_semantic_agent 模块")
    print("请确保 deep_semantic_agent.py 在同一目录下")
    sys.exit(1)


def get_api_key():
    """获取API密钥，优先使用环境变量"""
    api_key = os.getenv("TOKEN_AFFINITY_API_KEY")
    
    if not api_key:
        # 尝试从配置文件读取
        config_path = os.path.join(os.path.dirname(__file__), "config.json")
        if os.path.exists(config_path):
            try:
                import json
                with open(config_path, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    api_key = config.get('api_key')
            except:
                pass
    
    if not api_key:
        # 使用演示密钥（需要替换为您自己的）
        api_key = "sk-your-key-here"
        print("⚠️  警告：使用演示API密钥，请设置环境变量 TOKEN_AFFINITY_API_KEY")
    
    return api_key


def analyze_text(text, output_format="full"):
    """分析单个文本"""
    api_key = get_api_key()
    agent = DeepSemanticAgent(api_key)
    
    print(f"📝 分析文本 ({len(text)}字符):")
    print("-" * 60)
    print(f"{text[:100]}..." if len(text) > 100 else text)
    print("-" * 60)
    
    try:
        if output_format == "full":
            result = agent.analyze(text)
            return result
        elif output_format == "json":
            result = agent.analyze_structured(text)
            import json
            return json.dumps(result, indent=2, ensure_ascii=False)
        elif output_format == "summary":
            result = agent.analyze_structured(text)
            proto = result.get('prototype_analysis', {})
            motive = result.get('motivation_analysis', {})
            
            summary = f"""
🧠 分析摘要：
• 原型: {proto.get('main_prototype', 'N/A')}
• 动机: {', '.join(motive.get('primary_motivations', [])[:3])}
• 情绪: {result.get('extended_analysis', {}).get('emotion_granularity', {}).get('dominant_component', 'N/A')}
• 隐含指令: {result.get('extended_analysis', {}).get('hidden_instruction', 'N/A')}
            """
            return summary.strip()
    except Exception as e:
        return f"分析过程中出现错误：{str(e)}"


def analyze_file(file_path, output_format="full"):
    """分析文件中的所有文本"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read().strip()
        
        if not content:
            return "文件为空"
        
        print(f"📁 分析文件: {file_path}")
        return analyze_text(content, output_format)
    except FileNotFoundError:
        return f"找不到文件: {file_path}"
    except Exception as e:
        return f"读取文件错误：{str(e)}"


def interactive_mode():
    """交互模式：用户可以持续输入文本进行分析"""
    api_key = get_api_key()
    agent = DeepSemanticAgent(api_key)
    
    print("🧠 深层语义理解智能体 - 交互模式")
    print("=" * 60)
    print("输入 'quit' 或 'exit' 退出")
    print("输入 'help' 查看帮助")
    print("=" * 60)
    
    while True:
        try:
            # 获取用户输入
            user_input = input("\n📝 请输入要分析的文本 (或输入 help/q): ").strip()
            
            if user_input.lower() in ['quit', 'exit', 'q']:
                print("👋 再见！")
                break
            elif user_input.lower() in ['help', '?']:
                print("""
命令：
- help / ? : 显示帮助
- quit / exit / q : 退出
- demo : 查看示例分析
- format [full|summary|json] : 切换输出格式

分析选项（输入文本前添加）：
- @summary : 仅查看摘要
- @json : 查看JSON格式
                """)
                continue
            elif user_input.lower() == 'demo':
                demo_text = "我真服了，每次项目汇报都被安排在最后，大家早就听累了，谁还在意我说了什么。反正也没人当真。"
                print(f"📝 示例文本: {demo_text}")
                user_input = demo_text
            elif user_input.startswith('format '):
                # TODO: 实现格式切换
                print("格式切换功能即将推出")
                continue
            
            if not user_input:
                continue
            
            # 检查是否有格式指令
            output_format = "full"
            if user_input.startswith('@summary'):
                output_format = "summary"
                user_input = user_input[8:].strip()
            elif user_input.startswith('@json'):
                output_format = "json"
                user_input = user_input[5:].strip()
            
            print(f"\n🔍 分析中... (格式: {output_format})")
            
            # 执行分析
            if output_format == "full":
                result = agent.analyze(user_input)
                print("\n" + "=" * 60)
                print("分析结果：")
                print("=" * 60)
                print(result)
            elif output_format == "json":
                result = agent.analyze_structured(user_input)
                import json
                print("\n" + "=" * 60)
                print("JSON格式结果：")
                print("=" * 60)
                print(json.dumps(result, indent=2, ensure_ascii=False))
            elif output_format == "summary":
                result = agent.analyze_structured(user_input)
                proto = result.get('prototype_analysis', {})
                motive = result.get('motivation_analysis', {})
                power = result.get('extended_analysis', {}).get('power_dynamics', {})
                
                print("\n" + "=" * 60)
                print("分析摘要：")
                print("=" * 60)
                print(f"原型: {proto.get('main_prototype', 'N/A')}")
                print(f"备选: {proto.get('alternative_prototype', 'N/A')}")
                print(f"动机: {', '.join(motive.get('primary_motivations', [])[:3])}")
                print(f"权力姿态: {power.get('power_posture', 'N/A')}")
                print(f"关系邀请: {power.get('relationship_invitation', 'N/A')}")
                
                # 显示认知扭曲
                distortions = result.get('extended_analysis', {}).get('cognitive_distortions', [])
                if distortions:
                    print(f"认知扭曲: {len(distortions)}项")
                    for d in distortions[:3]:
                        print(f"  - {d.get('pattern', '未知')}: {d.get('text_segment', '')[:50]}...")
            
            print("=" * 60)
            
        except KeyboardInterrupt:
            print("\n\n👋 再见！")
            break
        except Exception as e:
            print(f"❌ 错误: {str(e)}")


def main():
    parser = argparse.ArgumentParser(
        description="深层语义理解智能体命令行界面",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例：
  %(prog)s -t "你的文本"           # 分析单行文本
  %(prog)s -f input.txt           # 分析文件内容
  %(prog)s -i                     # 进入交互模式
  %(prog)s -t "文本" --format json # JSON格式输出
  
环境变量：
  设置 TOKEN_AFFINITY_API_KEY 环境变量以使用您的API密钥
        """
    )
    
    parser.add_argument('-t', '--text', help='要分析的文本')
    parser.add_argument('-f', '--file', help='包含待分析文本的文件路径')
    parser.add_argument('-i', '--interactive', action='store_true', 
                       help='进入交互模式')
    parser.add_argument('--format', choices=['full', 'summary', 'json'], 
                       default='full', help='输出格式 (默认: full)')
    parser.add_argument('--output', help='输出结果到文件')
    
    args = parser.parse_args()
    
    if args.interactive:
        interactive_mode()
    elif args.text:
        result = analyze_text(args.text, args.format)
        
        if args.output:
            try:
                with open(args.output, 'w', encoding='utf-8') as f:
                    f.write(result)
                print(f"✅ 结果已保存到: {args.output}")
            except Exception as e:
                print(f"❌ 保存文件失败: {str(e)}")
        else:
            print("\n" + "=" * 60)
            print("分析结果：")
            print("=" * 60)
            print(result)
            print("=" * 60)
            
    elif args.file:
        result = analyze_file(args.file, args.format)
        
        if args.output:
            try:
                with open(args.output, 'w', encoding='utf-8') as f:
                    f.write(result)
                print(f"✅ 结果已保存到: {args.output}")
            except Exception as e:
                print(f"❌ 保存文件失败: {str(e)}")
        else:
            print("\n" + "=" * 60)
            print("分析结果：")
            print("=" * 60)
            print(result)
            print("=" * 60)
    else:
        # 没有参数时显示帮助并进入交互模式
        parser.print_help()
        print("\n" + "=" * 60)
        choice = input("进入交互模式? (y/n): ").lower()
        if choice in ['y', 'yes']:
            interactive_mode()
        else:
            print("请使用 -h 查看帮助")


if __name__ == '__main__':
    main()