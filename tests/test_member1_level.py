from ai_client import make_fake_ask
from service import make_cards


def test_wrong_level():
    ask = make_fake_ask("Q: a\nA: b")
    result = make_cards("筆記", "超級難", ask)
    assert result["ok"] is False
    assert result["message"] == "故意寫錯的訊息"
