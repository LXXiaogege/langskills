# -*- coding: utf-8 -*-
"""LangSkills 集成示例：将 skills 转为 LangChain Tools。"""

from pathlib import Path

from langskills import SkillsLoader

# 加载 skills 目录
skills_dir = Path(__file__).parent / "skills"
loader = SkillsLoader.from_directory(skills_dir)

# 转为 LangChain Tools（load_skill Tool，实现渐进式披露）
tools = loader.to_langchain_tools()

# 每个 tool 是 load_skill，agent 按需调用以加载完整 skill 内容
for t in tools:
    print(f"Tool: {t.name}")
    print(f"Description: {t.description[:200]}...")
    print()

# 示例：直接调用 load_skill
load_skill_tool = tools[0]
result = load_skill_tool.invoke({"skill_name": "PDF Text Extractor"})
print("Loaded skill content (first 300 chars):")
print(result[:300] if isinstance(result, str) else result)
