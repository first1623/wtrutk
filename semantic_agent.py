"""
语义理解智能体 - Semantic Understanding Agent
基于 Token Affinity gpt-5.5 模型
使用 OpenAI 兼容 API
"""

import openai
import json
from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
from enum import Enum


class Intent(Enum):
    """预定义意图类型"""
    GREETING = "greeting"
    QUESTION = "question"
    STATEMENT = "statement"
    COMMAND = "command"
    REQUEST = "request"
    FEEDBACK = "feedback"
    COMPLAINT = "complaint"
    UNKNOWN = "unknown"


class Sentiment(Enum):
    """情感极性"""
    POSITIVE = "positive"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"
    MIXED = "mixed"


@dataclass
class Entity:
    """实体信息"""
    text: str
    type: str
    start: int
    end: int
    confidence: float


@dataclass
class SemanticAnalysis:
    """语义分析结果"""
    intent: Intent
    intent_confidence: float
    sentiment: Sentiment
    sentiment_score: float
    entities: List[Entity]
    keywords: List[str]
    summary: str
    language: str
    topics: List[str]
    
    def to_dict(self) -> dict:
        result = asdict(self)
        result['intent'] = self.intent.value
        result['sentiment'] = self.sentiment.value
        result['entities'] = [asdict(e) for e in self.entities]
        return result


class SemanticUnderstandingAgent:
    """语义理解智能体"""
    
    SYSTEM_PROMPT = """你是一个专业的语义理解助手。你需要分析用户输入的文本，提取以下信息：

1. **意图识别**：判断用户的意图类型（打招呼、提问、陈述、命令、请求、反馈、投诉等）
2. **情感分析**：判断文本的情感极性（积极、消极、中性、混合）
3. **实体提取**：识别人名、地名、组织名、时间、数字等实体
4. **关键词提取**：提取文本中的核心关键词
5. **主题识别**：识别文本涉及的主题领域
6. **语言检测**：检测文本语言
7. **摘要生成**：生成简短的文本摘要

请以JSON格式输出分析结果。"""
    
    def __init__(self, api_key: str, base_url: str = "https://tokenaffinity.com/v1"):
        """初始化智能体"""
        self.client = openai.OpenAI(
            api_key=api_key,
            base_url=base_url
        )
        self.model = "gpt-5.5"
        self.max_tokens = 4096
    
    def analyze(self, text: str) -> SemanticAnalysis:
        """
        分析文本语义
        
        Args:
            text: 待分析的文本
            
        Returns:
            SemanticAnalysis: 语义分析结果
        """
        prompt = f"""请分析以下文本，返回JSON格式的分析结果：

文本：{text}

输出格式：
{{
    "intent": "意图类型",
    "intent_confidence": 0.0-1.0,
    "sentiment": "情感极性",
    "sentiment_score": -1.0到1.0,
    "entities": [
        {{"text": "实体文本", "type": "实体类型", "start": 0, "end": 10, "confidence": 0.9}}
    ],
    "keywords": ["关键词1", "关键词2"],
    "summary": "简短摘要",
    "language": "语言代码",
    "topics": ["主题1", "主题2"]
}}"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": self.SYSTEM_PROMPT},
                {"role": "user", "content": prompt}
            ],
            max_tokens=self.max_tokens,
            temperature=0.3
        )
        
        result_text = response.choices[0].message.content.strip()
        
        # 尝试解析JSON
        try:
            # 移除可能的markdown代码块
            if "```json" in result_text:
                result_text = result_text.split("```json")[1].split("```")[0]
            elif "```" in result_text:
                result_text = result_text.split("```")[1].split("```")[0]
            
            result = json.loads(result_text.strip())
            return self._parse_result(result)
        except (json.JSONDecodeError, IndexError):
            return self._create_fallback_result(text)
    
    def _parse_result(self, result: dict) -> SemanticAnalysis:
        """解析API返回的结果"""
        try:
            intent = Intent(result.get("intent", "unknown"))
        except ValueError:
            intent = Intent.UNKNOWN
            
        try:
            sentiment = Sentiment(result.get("sentiment", "neutral"))
        except ValueError:
            sentiment = Sentiment.NEUTRAL
        
        return SemanticAnalysis(
            intent=intent,
            intent_confidence=float(result.get("intent_confidence", 0.5)),
            sentiment=sentiment,
            sentiment_score=float(result.get("sentiment_score", 0.0)),
            entities=[Entity(**e) for e in result.get("entities", [])],
            keywords=result.get("keywords", []),
            summary=result.get("summary", ""),
            language=result.get("language", "zh"),
            topics=result.get("topics", [])
        )
    
    def _create_fallback_result(self, text: str) -> SemanticAnalysis:
        """创建默认结果"""
        return SemanticAnalysis(
            intent=Intent.UNKNOWN,
            intent_confidence=0.0,
            sentiment=Sentiment.NEUTRAL,
            sentiment_score=0.0,
            entities=[],
            keywords=[],
            summary=text[:100] if len(text) > 100 else text,
            language="zh",
            topics=[]
        )
    
    def batch_analyze(self, texts: List[str]) -> List[SemanticAnalysis]:
        """批量分析文本"""
        return [self.analyze(text) for text in texts]
    
    def compare_intent(self, text1: str, text2: str) -> float:
        """
        比较两个文本的意图相似度
        
        Returns:
            float: 0.0-1.0的相似度分数
        """
        analysis1 = self.analyze(text1)
        analysis2 = self.analyze(text2)
        
        # 基于意图和情感计算相似度
        intent_match = 1.0 if analysis1.intent == analysis2.intent else 0.0
        sentiment_diff = 1.0 - abs(analysis1.sentiment_score - analysis2.sentiment_score) / 2
        
        return (intent_match + sentiment_diff) / 2
    
    def extract_relations(self, text: str) -> List[Dict]:
        """
        提取文本中的关系
        
        Returns:
            List[Dict]: 关系列表 [{"subject": "", "predicate": "", "object": ""}]
        """
        prompt = f"""从以下文本中提取实体关系，以JSON数组格式输出：

文本：{text}

关系类型包括：属于、包含、对抗、协作、因果、影响等。
输出格式：
[
    {{"subject": "主语", "predicate": "关系", "object": "宾语", "confidence": 0.9}}
]"""
        
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[
                {"role": "system", "content": "你是一个关系抽取专家，擅长从文本中提取实体间的关系。"},
                {"role": "user", "content": prompt}
            ],
            max_tokens=self.max_tokens,
            temperature=0.3
        )
        
        result_text = response.choices[0].message.content.strip()
        
        try:
            if "```json" in result_text:
                result_text = result_text.split("```json")[1].split("```")[0]
            elif "```" in result_text:
                result_text = result_text.split("```")[1].split("```")[0]
            
            return json.loads(result_text.strip())
        except (json.JSONDecodeError, IndexError):
            return []


def demo():
    """演示用法"""
    API_KEY = "sk-your-key-here"
    
    agent = SemanticUnderstandingAgent(API_KEY)
    
    # 测试文本
    test_texts = [
        "我想了解一下明天的天气情况，北京会下雨吗？",
        "这个产品的质量太差了，完全不值这个价钱，我要求退货！",
        "你好，请问你们公司提供哪些服务？",
        "人工智能技术正在快速发展，ChatGPT和GPT-5将改变我们的生活方式。"
    ]
    
    print("=" * 60)
    print("Semantic Understanding Agent Demo")
    print("=" * 60)
    
    for text in test_texts:
        print(f"\n[TEXT] {text}")
        result = agent.analyze(text)
        print(f"   Intent: {result.intent.value} (confidence: {result.intent_confidence:.2f})")
        print(f"   Sentiment: {result.sentiment.value} (score: {result.sentiment_score:.2f})")
        print(f"   Keywords: {', '.join(result.keywords)}")
        print(f"   Topics: {', '.join(result.topics)}")
        print(f"   Summary: {result.summary}")
        if result.entities:
            print(f"   Entities: {[(e.text, e.type) for e in result.entities]}")
        print("-" * 60)
    
    # 关系抽取演示
    print("\n[RELATION EXTRACTION]")
    relation_text = "马云创立了阿里巴巴，阿里巴巴收购了饿了么，饿了么与美团存在竞争关系。"
    relations = agent.extract_relations(relation_text)
    print(f"Text: {relation_text}")
    for rel in relations:
        print(f"  {rel['subject']} --[{rel['predicate']}]--> {rel['object']}")


if __name__ == "__main__":
    demo()
