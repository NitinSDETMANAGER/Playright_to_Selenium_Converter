from playwright.sync_api import sync_playwright

def test_google_search():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.google.com")
        
        page.fill("textarea[name='q']", "Selenium vs Playwright")
        page.press("textarea[name='q']", "Enter")
        
        page.wait_for_selector("#search")
        assert "Selenium" in page.title()
        
        browser.close()

if __name__ == "__main__":
    test_google_search()
