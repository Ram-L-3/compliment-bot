import os
from playwright.sync_api import Page, expect

BASE_URL = os.getenv("BASE_URL", "http://localhost:5000")

def test_homepage_shows_a_compliment(page: Page):
    page.goto(BASE_URL)
    expect(page.locator("h1")).not_to_be_empty()
    expect(page.get_by_text("Refresh for another one.")).to_be_visible()

def test_compliment_changes_on_refresh(page: Page):
    seen = set()
    for _ in range(15):
        page.goto(BASE_URL)
        seen.add(page.locator("h1").inner_text())
    assert len(seen) > 1

def test_health_endpoint(page: Page):
    response = page.request.get(f"{BASE_URL}/health")
    assert response.ok
    assert response.json() == {"status": "ok"}

def test_api_returns_a_compliment(page: Page):
    response = page.request.get(f"{BASE_URL}/api/compliment")
    assert response.ok
    assert response.json()["compliment"]

def test_unknown_page_returns_404(page: Page):
    response = page.goto(f"{BASE_URL}/does-not-exist")
    assert response.status == 404

def test_no_javascript_errors(page: Page):
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.goto(BASE_URL)
    assert errors == []

def test_save_homepage_screenshot(page: Page):
    page.goto(BASE_URL)
    page.screenshot(path="qa/screenshots/homepage.png")