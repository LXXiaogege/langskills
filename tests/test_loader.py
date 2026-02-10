# -*- coding: utf-8 -*-
"""Tests for SkillsLoader."""

from pathlib import Path

import pytest

from langskills import SkillsLoader


@pytest.fixture
def skills_dir():
    return Path(__file__).parent.parent / "examples" / "skills"


def test_load_skills(skills_dir):
    loader = SkillsLoader.from_directory(skills_dir)
    names = loader.list_skill_names()
    assert "PDF Text Extractor" in names


def test_get_skill_summaries(skills_dir):
    loader = SkillsLoader.from_directory(skills_dir)
    summaries = loader.get_skill_summaries()
    assert len(summaries) >= 1
    pdf = next(s for s in summaries if s["name"] == "PDF Text Extractor")
    assert "Extract text" in pdf["description"]


def test_load_skill_content_progressive(skills_dir):
    loader = SkillsLoader.from_directory(skills_dir)
    content = loader.load_skill_content("PDF Text Extractor")
    assert content is not None
    assert "PDF" in content
    assert "parses" in content or "Extract" in content  # 完整 skill 内容


def test_to_langchain_tools(skills_dir):
    loader = SkillsLoader.from_directory(skills_dir)
    tools = loader.to_langchain_tools()
    assert len(tools) == 1
    tool = tools[0]
    assert tool.name == "load_skill"
    result = tool.invoke({"skill_name": "PDF Text Extractor"})
    assert isinstance(result, str)
    assert "PDF" in result
