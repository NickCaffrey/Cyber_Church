from app.services.moderation import contains_privacy_info, normalize_text, validate_prayer_content


def test_normalize_text_collapses_spaces_and_case():
    assert normalize_text("  HeLLo   世界 ") == "hello世界"


def test_detect_privacy_patterns():
    assert contains_privacy_info("我的手机号是13800138000")
    assert contains_privacy_info("邮箱 abc@example.com")


def test_validate_prayer_content_rejects_empty():
    ok, reason = validate_prayer_content("", ["作弊"])
    assert not ok
    assert "不能为空" in reason


def test_validate_prayer_content_rejects_sensitive_word():
    ok, reason = validate_prayer_content("想买答案", ["买答案"])
    assert not ok
    assert "安全策略" in reason


def test_validate_prayer_content_accepts_normal_text():
    ok, reason = validate_prayer_content("愿高数顺利收官", ["代考"])
    assert ok
    assert reason == ""
