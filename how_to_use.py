"""深层语义理解智能体使用指南

三种调用方式：
1. 直接运行脚本（输入文本分析）
2. 作为模块导入到自己的Python代码中
3. 使用命令行快速分析
"""

import sys
import os
from deep_semantic_agent import DeepSemanticAgent

# 方式1：直接作为脚本运行
def method1_direct_script():
    """方式1：最简单的直接使用"""
    
    # 设置你的API密钥
    API_KEY = "sk-your-key-here"
    
    # 创建智能体实例
    agent = DeepSemanticAgent(API_KEY)
    
    # 准备分析文本
    text = "我真服了，每次项目汇报都被安排在最后，大家早就听累了，谁还在意我说了什么。反正也没人当真。"
    
    # 执行分析
    print("🧠 执行深层语义分析...")
    result = agent.analyze(text)
    
    print("\n" + "="*60)
    print("分析结果：")
    print("="*60)
    print(result)
    
    return agent

# 方式2：作为模块导入使用
def method2_as_module():
    """方式2：在自己的Python项目中使用"""
    
    # 在你的代码中这样导入：
    # from deep_semantic_agent import DeepSemanticAgent
    
    API_KEY = "sk-your-key-here"
    
    # 创建智能体
    agent = DeepSemanticAgent(API_KEY)
    
    # 方法1：获取完整分析报告
    text = "这个项目进展太慢了，如果再不加快速度，我们就要错过截止日期了！"
    full_report = agent.analyze(text)
    
    # 方法2：获取结构化JSON结果
    structured_data = agent.analyze_structured(text)
    
    print("\n📊 结构化分析示例：")
    print(f"原型: {structured_data.get('prototype_analysis', {}).get('main_prototype')}")
    print(f"动机: {structured_data.get('motivation_analysis', {}).get('primary_motivations')}")
    
    return agent

# 方式3：使用环境变量
def method3_with_env_vars():
    """方式3：使用环境变量管理API密钥"""
    
    # 设置环境变量（在命令行中执行）：
    # Windows: set TOKEN_AFFINITY_API_KEY=your_key_here
    # Mac/Linux: export TOKEN_AFFINITY_API_KEY=your_key_here
    
    # 从环境变量读取API密钥
    API_KEY = os.getenv("TOKEN_AFFINITY_API_KEY")
    
    if not API_KEY:
        print("⚠️  请先设置环境变量 TOKEN_AFFINITY_API_KEY")
        print("示例：set TOKEN_AFFINITY_API_KEY=sk-your-key-here")
        return None
    
    agent = DeepSemanticAgent(API_KEY)
    print(f"✅ 成功创建智能体，使用模型: {agent.model}")
    return agent

# 创建快捷调用函数
def quick_analysis(text: str, api_key: str = None):
    """快捷分析函数"""
    if not api_key:
        api_key = "sk-your-key-here"
    
    agent = DeepSemanticAgent(api_key)
    return agent.analyze(text)

# 生成使用指南
def generate_usage_guide():
    """生成完整的使用指南"""
    
    guide = """# 深层语义理解智能体使用指南

## 📦 安装依赖
```bash
pip install openai
```

## 🔑 API密钥管理
### 方式A：直接写在代码中（仅测试用）
```python
API_KEY = "sk-fcd62c20d8d900..."
```

### 方式B：使用环境变量（推荐）
```bash
# Windows
set TOKEN_AFFINITY_API_KEY=sk-fcd62c20d8d900...

# Mac/Linux
export TOKEN_AFFINITY_API_KEY=sk-fcd62c20d8d900...
```

## 🚀 三种调用方式

### 1. 直接运行演示脚本
```bash
python deep_semantic_agent.py
```

### 2. 导入为模块使用
```python
from deep_semantic_agent import DeepSemanticAgent

agent = DeepSemanticAgent(API_KEY)
result = agent.analyze("你的文本")
```

### 3. 使用快捷分析函数
```python
from how_to_use import quick_analysis

report = quick_analysis("你的文本")
```

## 📝 核心方法

| 方法 | 功能 | 返回类型 |
|------|------|----------|
| `.analyze(text)` | 完整10维度分析报告 | Markdown字符串 |
| `.analyze_structured(text)` | JSON结构化分析结果 | Python字典 |
| `.batch_analyze([text1, text2])` | 批量分析多个文本 | 字符串列表 |
| `.export_report(analysis, "report.md")` | 导出分析报告为MD文件 | 文件路径 |

## 💡 示例代码
```python
from deep_semantic_agent import DeepSemanticAgent
import os

# 创建智能体
api_key = os.getenv("TOKEN_AFFINITY_API_KEY")
agent = DeepSemanticAgent(api_key)

# 分析单个文本
text = "我觉得这个方案还有改进空间..."
analysis = agent.analyze(text)
print(analysis)

# 获取结构化数据
structured = agent.analyze_structured(text)
print(f"原型: {structured['prototype_analysis']['main_prototype']}")

# 批量分析
texts = ["文本1", "文本2", "文本3"]
results = agent.batch_analyze(texts)
```

## ⚙️ 自定义配置
```python
agent = DeepSemanticAgent(
    api_key="your_key",
    base_url="https://tokenaffinity.com/v1",  # 可自定义
    model="gpt-5.5",  # 默认
    max_tokens=8000   # 可调整
)
```
"""
    
    return guide

if __name__ == "__main__":
    print("="*60)
    print("深层语义理解智能体使用指南")
    print("="*60)
    
    print("\n方法1演示：直接运行智能体")
    print("-"*40)
    # method1_direct_script()
    
    print("\n方法2演示：作为模块使用")
    print("-"*40)
    # method2_as_module()
    
    print("\n📖 完整使用指南：")
    print("-"*40)
    print(generate_usage_guide())
    
    print("\n💡 立即开始使用：")
    print("1. 保存您的API密钥: set TOKEN_AFFINITY_API_KEY=your_key")
    print("2. 运行: python deep_semantic_agent.py")
    print("3. 或在您的代码中: from deep_semantic_agent import DeepSemanticAgent")
    
    print("\n" + "="*60)