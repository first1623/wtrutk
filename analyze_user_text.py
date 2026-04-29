"""快速分析用户提供的文本"""
from deep_semantic_agent import DeepSemanticAgent

API_KEY = "sk-your-key-here"

user_text = "我真服了，每次项目汇报都被安排在最后，大家早就听累了，谁还在意我说了什么。反正也没人当真。"

print("=" * 80)
print("User Text Analysis")
print("=" * 80)
print(f"Text: {user_text}")

agent = DeepSemanticAgent(API_KEY)

print("\n[FULL DEEP ANALYSIS]")
print("-" * 80)

# 获取完整的文本分析
full_analysis = agent.analyze(user_text)
print(full_analysis)

print("\n\n[STRUCTURED ANALYSIS]")
print("-" * 80)

# 获取结构化分析（JSON格式）
structured = agent.analyze_structured(user_text)

if "error" not in structured:
    print("JSON Structure Summary:")
    
    # 原型判断
    proto = structured.get("prototype_analysis", {})
    print(f"Prototype: {proto.get('main_prototype', 'N/A')} (alt: {proto.get('alternative_prototype', 'N/A')})")
    for evidence in proto.get("evidence", []):
        print(f"  Evidence: {evidence[:80]}...")
    
    # 动机分析
    motive = structured.get("motivation_analysis", {})
    print(f"\nMotivations:")
    for i, m in enumerate(motive.get("primary_motivations", []), 1):
        print(f"  {i}. {m}")
    print(f"  Unacknowledged: {motive.get('unacknowledged_motivation', 'N/A')}")
    
    # 认知扭曲
    exts = structured.get("extended_analysis", {})
    distortions = exts.get("cognitive_distortions", [])
    if distortions:
        print(f"\nCognitive Distortions: {len(distortions)} found")
        for dist in distortions:
            print(f"  - {dist.get('pattern', 'Unknown')}: {dist.get('text_segment', '')}")
    else:
        print("\nCognitive Distortions: None found")
    
    # 权力姿态
    power = exts.get("power_dynamics", {})
    print(f"\nPower Dynamics:")
    print(f"  Posture: {power.get('power_posture', 'N/A')}")
    print(f"  Action: {power.get('relationship_action', 'N/A')}")
    print(f"  Invitation: {power.get('relationship_invitation', 'N/A')}")
    
else:
    print(f"Error in structured analysis: {structured.get('error', 'Unknown error')}")

print("\n" + "=" * 80)
print("Analysis complete!")
print("=" * 80)