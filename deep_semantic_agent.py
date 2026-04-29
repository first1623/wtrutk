"""
深层语义理解智能体 - Deep Semantic Understanding Agent
基于 Token Affinity gpt-5.5 模型
包含原型判断、动机分析、认知扭曲识别等10个深度维度分析
"""

import openai
import json
from typing import List, Dict, Optional


class DeepSemanticAgent:
    """深层语义理解智能体 - 包含原型判断、动机分析等10个维度"""
    
    SYSTEM_PROMPT = """你是文本深层理解智能体。请对给定文本进行多维度深度分析，严格按照以下结构输出分析结果。"""

    DEEP_ANALYSIS_PROMPT = """请对以下文本进行深度分析：
文本："{text}"

【原型判断】
- 主要原型：
- 备选原型：
- 判断依据（关键语句/意象）：

【动机分析】
- 最可能的真实动机（1-3项）：
- 动机推理链（从文本哪些线索得出）：
- 作者最不可能承认但实际存在的动机：

【实际传达的内容】
- 信息层（发生了什么/事实主张）：
- 关系层（作者将自己置于何种位置）：
- 情感载荷（读者最可能感受到的情绪）：
- 与字面意思的核心偏差：

【扩展分析】
4. 认知扭曲与思维模式
   - 识别文本中是否存在以下模式（可多选）：
     - 二分法思维 / 非黑即白
     - 过度概括（"总是""从不""所有人"）
     - 个人化归因（不该自己负责的事归咎自己）
     - 读心术（断言他人想法）
     - 情感推理（"我感觉…所以事实是…"）
     - 灾难化（夸大负面后果）
     - 应该陈述（"必须""理应"）
   - 输出格式：列出命中项 + 对应的原文片段

5. 权力姿态与关系诉求
   - 权力姿态：判断说话人将自己置于【上位/下位/平等/测试/不确定】
   - 关系动作：选择【控制/讨好/回避/对抗/合作/依赖/其他】
   - 理想关系模板：文本暗示的期望关系类型（如"师生""交易伙伴""竞争者""依赖-被依赖"）
   - 对接收者的关系邀请：希望对方如何回应（如"服从""安慰""认可""反驳""行动"）

6. 缺省前提与未说出的假设
   - 列出文本成立所依赖但未明说的"理所应当"条件（至少1条，至多3条）
   - 示例前提格式："X应该做Y""只有Z才算成功""正常人都认为…"。

7. 时间指向与变化预期
   - 时间锚点：【过去/现在/未来/混合】
   - 对改变的态度：【期待改善/恐惧恶化/希望保持静止/渴望突变/不确定】
   - 时间压力感：【紧迫/从容/拖延/永恒-停滞】

8. 情感粒度（精细化情绪）
   - 基础情绪大类（喜怒哀惧惊）之外的细分：
     - 例如：羞耻型愤怒、失望型悲伤、焦虑型恐惧、自豪型喜悦
   - 情感混合度（是否混杂两种以上）
   - 输出格式：情绪标签 + 主导成分 + 次要成分（若有）

9. 可信度与可证伪性评估
   - 事实主张部分：识别哪些陈述可被客观证据证实/证伪
   - 立场/价值判断部分：不做真假断言，只标注"不可证伪"
   - 输出：事实类断言清单 + 各条的可核实性（高/中/低）

10. 对接收者的隐含指令
    - 说话人最想让对方"做"或"不做"的一件事（即使没有明说）
    - 以祈使句格式重写："（隐含地）请对方……"
    - 示例："（隐含地）请对方不要再追问下去""请对方主动承担责任"。"""

    def __init__(self, api_key: str, base_url: str = "https://tokenaffinity.com/v1"):
        """初始化深层分析智能体"""
        self.client = openai.OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        self.model = "gpt-5.5"
        self.max_tokens = 8000  # 深层分析需要更多tokens
    
    def analyze(self, text: str) -> str:
        """
        执行深层语义分析
        
        Args:
            text: 待分析的文本
            
        Returns:
            str: 完整的深层分析报告
        """
        prompt = self.DEEP_ANALYSIS_PROMPT.format(text=text)
        
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": self.SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=0.2  # 降低温度以获得更一致的分析
            )
            
            result = response.choices[0].message.content.strip()
            return result
            
        except Exception as e:
            return f"分析过程中出现错误：{str(e)}"
    
    def analyze_structured(self, text: str) -> Dict:
        """
        返回结构化深层分析结果（JSON格式）
        """
        prompt = f"""请对以下文本进行深度分析，并以JSON格式输出结果：

文本："{text}"

输出格式要求：
{{
    "prototype_analysis": {{
        "main_prototype": "",
        "alternative_prototype": "",
        "evidence": []
    }},
    "motivation_analysis": {{
        "primary_motivations": [],
        "evidence_chain": [],
        "unacknowledged_motivation": ""
    }},
    "actual_content": {{
        "information_layer": "",
        "relationship_layer": "",
        "emotional_payload": "",
        "literal_deviation": ""
    }},
    "extended_analysis": {{
        "cognitive_distortions": [],
        "power_dynamics": {{
            "power_posture": "",
            "relationship_action": "",
            "ideal_relationship_template": "",
            "relationship_invitation": ""
        }},
        "hidden_assumptions": [],
        "temporal_analysis": {{
            "time_anchor": "",
            "change_attitude": "",
            "time_pressure": ""
        }},
        "emotion_granularity": {{
            "sub_emotions": [],
            "emotional_mix": "",
            "dominant_component": "",
            "secondary_component": ""
        }},
        "verifiability": {{
            "factual_claims": [],
            "value_judgments": []
        }},
        "hidden_instruction": ""
    }}
}}"""

        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "你是JSON格式输出的文本深层分析专家。"},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=self.max_tokens,
                temperature=0.1
            )
            
            result_text = response.choices[0].message.content.strip()
            
            # 解析JSON结果
            if "```json" in result_text:
                result_text = result_text.split("```json")[1].split("```")[0]
            elif "```" in result_text:
                result_text = result_text.split("```")[1].split("```")[0]
            
            return json.loads(result_text.strip())
            
        except json.JSONDecodeError:
            return {"error": "无法解析JSON结果"}
        except Exception as e:
            return {"error": str(e)}
    
    def batch_analyze(self, texts: List[str]) -> List[str]:
        """批量分析文本"""
        return [self.analyze(text) for text in texts]
    
    def export_report(self, analysis_text: str, output_path: str = "deep_analysis_report.md"):
        """导出分析报告为Markdown文件"""
        report = f"""# 深层语义分析报告

## 分析概况
- 生成时间: {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
- 模型: {self.model}
- 分析维度: 10个

{analysis_text}

## 分析维度说明
1. **原型判断** - 识别文本背后的原型模式
2. **动机分析** - 挖掘表面之下的真实动机
3. **实际传达内容** - 区分信息层与关系层
4. **认知扭曲** - 识别非理性思维模式
5. **权力姿态** - 分析人际定位与关系诉求
6. **缺省前提** - 揭示未言明的假设
7. **时空分析** - 时间指向与变化预期
8. **情感粒度** - 精细化情绪识别
9. **可信度评估** - 事实与价值的可证伪性
10.**隐含指令** - 挖掘希望对方采取的行动
"""
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(report)
        
        return output_path


def demo():
    """深层语义分析演示"""
    API_KEY = "sk-your-key-here"
    
    agent = DeepSemanticAgent(API_KEY)
    
    # 测试文本 - 不同场景
    test_texts = [
        "这个项目的进度太慢，如果再这样下去，我们团队就会失去客户的信任，整个季度目标都会泡汤！",
        "我觉得您昨天在会上提出的方案很有创意，但实施起来可能有些困难，我们可以再讨论一下备选方案吗？",
        "我已经说过很多次了，这个功能必须在下周五之前上线，没有任何商量的余地！",
        "我真的很抱歉总是麻烦您，我知道您很忙，但我确实不知道该怎么办才好..."
    ]
    
    print("=" * 80)
    print("Deep Semantic Understanding Agent Demo")
    print("=" * 80)
    
    # 测试第一个文本的完整分析
    print(f"\n[ANALYSIS 1] Full Text Analysis")
    print("-" * 80)
    print(f"Text: {test_texts[0]}")
    
    analysis = agent.analyze(test_texts[0])
    print(f"\n{analysis}")
    
    # 测试所有文本的简要分析（只测原型和动机）
    print(f"\n[COMPARATIVE ANALYSIS] Multiple Texts")
    print("-" * 80)
    
    for i, text in enumerate(test_texts, 1):
        print(f"\nText {i}: {text[:60]}...")
        structure = agent.analyze_structured(text)
        
        if "error" not in structure:
            proto = structure.get("prototype_analysis", {})
            motive = structure.get("motivation_analysis", {})
            
            print(f"  Prototype: {proto.get('main_prototype', 'N/A')}")
            print(f"  Motivation: {', '.join(motive.get('primary_motivations', []))[:50]}...")
            print(f"  Power Posture: {structure.get('extended_analysis', {}).get('power_dynamics', {}).get('power_posture', 'N/A')}")
        else:
            print("  Cannot get structured analysis")
    
    print("\n" + "=" * 80)
    print("Analysis complete! Use .analyze_structured() for JSON format results")
    print(f"Usage: agent = DeepSemanticAgent('YOUR_API_KEY')")
    print("=" * 80)


if __name__ == "__main__":
    demo()