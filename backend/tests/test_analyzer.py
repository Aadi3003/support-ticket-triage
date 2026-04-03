from app.analyzer import classify_ticket


def test_billing_classification():
    result = classify_ticket("I was charged twice and need a refund ASAP")
    assert result["category"] == "Billing"


def test_technical_priority_high():
    result = classify_ticket("The app is down in production and it is critical")
    assert result["category"] == "Technical"
    assert result["priority"] in ["P0", "P1"]


def test_account_classification():
    result = classify_ticket("I cannot login to my account and need a password reset")
    assert result["category"] == "Account"


def test_feature_request_classification():
    result = classify_ticket("Please add dark mode as a feature request")
    assert result["category"] == "Feature Request"


def test_security_custom_rule():
    result = classify_ticket("My account was hacked and this is urgent")
    assert result["priority"] in ["P0", "P1"]
    assert "custom_rule:security_escalation" in result["signals"]