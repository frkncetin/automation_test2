import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.chrome.options import Options
 
@pytest.fixture(scope="session")
def base_url():
    return "http://localhost:4200"
 
@pytest.fixture(scope="function")
def driver():
    chrome_options = Options()
    
    # Selenium Manager otomatik olarak uygun ChromeDriver'ı indirecek
    driver = webdriver.Chrome(options=chrome_options)
   
    driver.maximize_window()
    yield driver
   
    driver.quit()