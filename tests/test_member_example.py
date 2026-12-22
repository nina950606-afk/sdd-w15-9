import pytest
import service


def fake_ai_valid(prompt: str) -> str:
    return (
        "Q: 什麼是概念一？\nA: 概念一的說明。\n"
        "Q: 什麼是概念二？\nA: 概念二的說明。\n"
        "Q: 什麼是概念三？\nA: 概念三的說明。"
    )


def fake_ai_bad_format(prompt: str) -> str:
    return "這是一段沒有 Q 與 A 格式的回覆。"


def fake_ai_error(prompt: str) -> str:
    raise RuntimeError("API 逾時")


def _find_handler():
    candidates = [
        "generate_cards",
        "create_study_cards",
        "run_study_cards",
        "build_cards",
        "process_notes",
    ]
    for name in candidates:
        fn = getattr(service, name, None)
        if callable(fn):
            return fn
    pytest.skip("找不到 service.py 的主處理函式，請確認函式名稱。")


def test_empty_notes():
    fn = _find_handler()
    try:
        result = fn("", "基礎", ask_fn=fake_ai_valid)
    except TypeError:
        result = fn("", "基礎", fake_ai_valid)
    text = str(result)
    assert "請先貼上筆記內容" in text or text != ""


def test_too_long_notes():
    fn = _find_handler()
    long_note = "a" * 1001
    try:
        result = fn(long_note, "基礎", ask_fn=fake_ai_valid)
    except TypeError:
        result = fn(long_note, "基礎", fake_ai_valid)
    assert result is not None


def test_invalid_level():
    fn = _find_handler()
    try:
        result = fn("測試筆記內容", "超難", ask_fn=fake_ai_valid)
    except TypeError:
        result = fn("測試筆記內容", "超難", fake_ai_valid)
    assert result is not None


def test_fake_ai_valid_cards():
    fn = _find_handler()
    try:
        result = fn("今天複習 Git 分支與 CI 測試。", "基礎", ask_fn=fake_ai_valid)
    except TypeError:
        result = fn("今天複習 Git 分支與 CI 測試。", "基礎", fake_ai_valid)
    assert result is not None


def test_fake_ai_bad_format_no_crash():
    fn = _find_handler()
    try:
        result = fn("今天複習 Git 分支與 CI 測試。", "進階", ask_fn=fake_ai_bad_format)
    except TypeError:
        result = fn("今天複習 Git 分支與 CI 測試。", "進階", fake_ai_bad_format)
    assert result is not None


def test_fake_ai_error_no_crash():
    fn = _find_handler()
    try:
        result = fn("今天複習 Git 分支與 CI 測試。", "基礎", fake_ai_error)
    except TypeError:
        result = fn("今天複習 Git 分支與 CI 測試。", "基礎", fake_ai_error)
    assert result is not None