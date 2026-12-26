"""Illustrative Selenium + PyTest login test.
Configure BASE_URL and valid demo credentials for an authorized test site.
"""
import os
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.fixture
def driver():
    browser = webdriver.Chrome()
    browser.maximize_window()
    yield browser
    browser.quit()

def test_login_form_is_visible(driver):
    base_url = os.getenv("BASE_URL")
    if not base_url:
        pytest.skip("Set BASE_URL to an authorized demo application")
    driver.get(base_url)
    wait = WebDriverWait(driver, 10)
    assert wait.until(EC.visibility_of_element_located((By.NAME, "username")))
    assert driver.find_element(By.NAME, "password").is_displayed()
