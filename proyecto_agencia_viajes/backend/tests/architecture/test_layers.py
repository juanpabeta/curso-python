from pathlib import Path


def test_domain_rules_and_services_do_not_import_http_or_sql():
    root = Path(__file__).parents[2] / "app"
    forbidden = ("fastapi", "sqlalchemy", "pydantic", "routes")
    for folder in ("clients", "inquiries", "interactions", "reminders", "reports"):
        for path in (root / folder).glob("rules.py"):
            text = path.read_text(encoding="utf-8").lower()
            assert not any(token in text for token in forbidden), path
        for path in (root / folder).glob("services.py"):
            text = path.read_text(encoding="utf-8").lower()
            assert "fastapi" not in text and "routes" not in text and "repository.py" not in text, path
