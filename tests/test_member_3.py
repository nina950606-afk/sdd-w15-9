from config import LEVELS, MAX_INPUT_CHARS
from service import format_cards, make_cards, parse_cards


def fake_ai(prompt: str) -> str:
    return "Q: Câu hỏi mẫu?\nA: Đáp án mẫu.\n\nQ: Câu hỏi 2?\nA: Đáp án 2."


def test_empty_notes():
    res = make_cards("", LEVELS[0], ask=fake_ai)
    assert res["ok"] is False
    assert res["cards"] == []


def test_too_long_notes():
    res = make_cards("a" * (MAX_INPUT_CHARS + 1), LEVELS[0], ask=fake_ai)
    assert res["ok"] is False
    assert res["cards"] == []


def test_invalid_level():
    res = make_cards("筆記內容", "KHONG_HOP_LE", ask=fake_ai)
    assert res["ok"] is False
    assert res["cards"] == []


def test_ai_exception_handled():
    def boom(_prompt: str) -> str:
        raise RuntimeError("network error")

    res = make_cards("筆記內容", LEVELS[0], ask=boom)
    assert res["ok"] is False
    assert res["cards"] == []


def test_bad_ai_format():
    res = make_cards("筆記內容", LEVELS[0], ask=lambda _p: "không có Q A")
    assert res["ok"] is False
    assert res["cards"] == []


def test_valid_cards_with_fake_ai():
    res = make_cards("今天學了 Git 分支與 PR。", LEVELS[0], ask=fake_ai)
    assert res["ok"] is True
    assert len(res["cards"]) == 2
    assert "Q1." in format_cards(res["cards"])


def test_parse_cards_fullwidth_colon():
    cards = parse_cards("Q：題目\nA：答案")
    assert cards == [{"q": "題目", "a": "答案"}]