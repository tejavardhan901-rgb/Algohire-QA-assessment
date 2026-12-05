from playwright.sync_api import expect
from automation.pages.home_page import HomePage

def test_homepage_loads(page):
    home = HomePage(page)
    home.open_home()
    expect(page.locator("body")).to_be_visible()
    assert page.url.startswith("https://automationintesting.online")

def test_room_content_is_present(page):
    home = HomePage(page)
    home.open_home()
    # Broad content assertion avoids depending on an unverified CSS selector.
    expect(page.locator("body")).to_contain_text("Rooms")

def test_contact_form_controls_are_present(page):
    home = HomePage(page)
    home.open_home()
    # Verify locators against the live DOM before relying on this test.
    expect(page.locator("#name")).to_be_visible()
    expect(page.locator("#email")).to_be_visible()
    expect(page.get_by_role("textbox").nth(4)).to_be_visible()
