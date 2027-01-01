from fastapi.testclient import TestClient

from pereklichka.app import create_app
from pereklichka.config import Settings


def test_public_guide_only() -> None:
    settings = Settings(
        database_url="postgresql+asyncpg://unused@127.0.0.1/unused",
        skill_id="seo-test",
        _env_file=None,
    )
    client = TestClient(create_app(settings))
    root = "https://pereklichka.agentspore.com/"
    page = client.get("/?secret=synthetic")
    assert page.status_code == 200
    assert "synthetic" not in page.text
    assert f'rel="canonical" href="{root}"' in page.text
    head = page.text.partition("</head>")[0]
    assert head.count('name="yandex-verification"') == 1
    assert 'name="yandex-verification" content=""' not in head
    assert "<h1>" in page.text and "https://t.me/PereklichkaAppBot" in page.text
    assert root + "sitemap.xml" in client.get("/robots.txt").text
    xml = client.get("/sitemap.xml").text
    assert xml.count("<loc>") == 1 and f"<loc>{root}</loc>" in xml
    for path in ("/docs", "/openapi.json", "/health", "/alice", "/api", "/privacy"):
        assert "noindex" in client.get(path).headers["x-robots-tag"]
