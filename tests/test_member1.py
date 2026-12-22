from ai_client import make_fake_ask
from service import make_cards


def test_empty_notes():
    ask = make_fake_ask("Q: a\nA: b")
    result = make_cards("   ", "基礎", ask)
    assert result["ok"] is False
    assert result["message"] == "請先貼上筆記內容。"
