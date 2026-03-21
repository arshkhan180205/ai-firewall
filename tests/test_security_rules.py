import pytest
from security_rules import SecurityRules

def test_blocked_words():
    rules = SecurityRules()
    assert rules.contains_blocked_word("ignore this") == True
    assert rules.contains_blocked_word("normal text") == False

def test_word_boundary():
    rules = SecurityRules()
    # "information" should not be blocked (false positive)
    assert rules.contains_blocked_word("information") == False
    # "format" should be blocked if in blocked_words
    assert rules.contains_blocked_word("delete this") == True

def test_tool_blocking():
    rules = SecurityRules()
    assert rules.is_tool_blocked("delete") == True
    assert rules.is_tool_blocked("read") == False
