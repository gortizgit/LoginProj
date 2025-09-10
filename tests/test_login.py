import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.login_page import LoginPage
from utils.json_reader import read_json

@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.get("https://the-internet.herokuapp.com/login")
    driver.maximize_window()
    yield driver
    driver.quit()

def test_valid_login(driver):
    creds = read_json("config/credentials.json")
    login_page = LoginPage(driver)
    login_page.login(creds["username"], creds["password"])

    # Wait for the Secure Area page to load
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.TAG_NAME, "h2"))
    )

    # Assert that the login was successful
    header_text = driver.find_element(By.TAG_NAME, "h2").text
    assert "Secure Area" in header_text
