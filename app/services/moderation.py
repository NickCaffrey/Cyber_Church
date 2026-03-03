import re
import unicodedata


PHONE_RE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
ID_CARD_RE = re.compile(r"(?<!\d)\d{17}[\dXx](?!\d)")
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def normalize_text(text: str) -> str:
    normalized = unicodedata.normalize("NFKC", text or "")
    normalized = normalized.lower()
    normalized = re.sub(r"\s+", "", normalized)
    return normalized


def match_sensitive_word(content: str, sensitive_words: list[str]) -> bool:
    normalized_content = normalize_text(content)
    for word in sensitive_words:
        if normalize_text(word) and normalize_text(word) in normalized_content:
            return True
    return False


def contains_privacy_info(content: str) -> bool:
    raw = content or ""
    return bool(PHONE_RE.search(raw) or ID_CARD_RE.search(raw) or EMAIL_RE.search(raw))


def validate_prayer_content(content: str, sensitive_words: list[str], max_length: int = 300) -> tuple[bool, str]:
    if not content or not content.strip():
        return False, "祈祷内容不能为空。"

    if len(content.strip()) > max_length:
        return False, f"祈祷内容不能超过 {max_length} 字。"

    if contains_privacy_info(content):
        return False, "请勿发布手机号、邮箱、身份证等隐私信息。"

    if match_sensitive_word(content, sensitive_words):
        return False, "内容触发安全策略，请修改后再试。"

    return True, ""
