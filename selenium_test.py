from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
import time

def test_google_search():
    driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()))
    driver.get("https://www.google.com")
    
    search_box = driver.find_element(By.NAME, "q")
    search_box.send_keys("Selenium vs Playwright")
    search_box.submit()
    
    time.sleep(2)
    assert "Selenium" in driver.title
    
    driver.quit()

if __name__ == "__main__":
    test_google_search()
