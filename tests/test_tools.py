"""ツールのテスト（LLMもAPIキーも使わない）。"""

import json

from app import tools


def test_glossary_ids_are_unique_and_related_links_exist():
    terms = tools.load_glossary()
    ids = [t["id"] for t in terms]
    assert len(ids) == len(set(ids))
    for t in terms:
        for r in t["related"]:
            assert r in ids, f"{t['id']} の related に存在しない id: {r}"


def test_search_finds_term_by_name_and_alias():
    for query in ["LoRA", "lora", "Low-Rank Adaptation"]:
        hits = json.loads(tools.search_glossary(query))
        assert hits[0]["term"] == "LoRA", query


def test_search_finds_course_specific_term():
    hits = json.loads(tools.search_glossary("lecNN-start"))
    assert hits[0]["term"] == "lecNN-start タグ"


def test_search_limits_number_of_results():
    hits = json.loads(tools.search_glossary("エージェント"))
    assert 1 <= len(hits) <= tools.MAX_RESULTS


def test_search_reports_not_found():
    assert "見つかりませんでした" in tools.search_glossary("存在しない用語xyz")


def test_lecture_summary():
    assert "エージェント" in tools.get_lecture_summary(3)
    assert "まだありません" in tools.get_lecture_summary(99)


def test_default_question_of_lecture1_is_answerable_from_glossary():
    """第1回の既定の質問（app.ask）は、第3回のエージェントが用語集で正しく答えられること。"""
    from app.ask import DEFAULT_QUESTION

    assert "3レベル" in DEFAULT_QUESTION
    hits = json.loads(tools.search_glossary("3レベル"))
    assert hits[0]["term"] == "宿題の3レベル"


def test_make_quiz_returns_question_and_answer_of_the_lecture():
    quiz = json.loads(tools.make_quiz(2))
    assert quiz["question"].endswith("の意味は？")
    lecture2 = {t["term"]: t["definition"] for t in tools.load_glossary() if t["lecture"] == 2}
    term = quiz["question"].removeprefix("「").removesuffix("」の意味は？")
    assert lecture2[term] == quiz["answer"]


def test_make_quiz_reports_lecture_without_terms():
    assert "用語集にありません" in tools.make_quiz(0)
    message = tools.make_quiz(99)
    assert "第99回" in message
    assert "用意されている回:" in message


def test_save_learning_log_writes_file_and_rejects_empty(tmp_path, monkeypatch):
    monkeypatch.setattr(tools, "LEARNING_LOG_DIR", tmp_path / "learning_log")
    message = tools.save_learning_log("../../evil", "LoRAを学んだ")
    files = list((tmp_path / "learning_log").glob("*.md"))
    assert len(files) == 1 and "保存しました" in message  # title に ../ があっても外には書かない
    assert "LoRAを学んだ" in files[0].read_text(encoding="utf-8")
    assert "保存しませんでした" in tools.save_learning_log("", "x")
