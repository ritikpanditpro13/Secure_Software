
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://opensource-demo.orangehrmlive.com/"
USERNAME = "Admin"
PASSWORD = "admin123"


def login(driver, username, password):
    driver.get(URL)

    wait = WebDriverWait(driver, 20)

    user_field = wait.until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )
    user_field.send_keys(username)

    password_field = driver.find_element(By.NAME, "password")
    password_field.send_keys(password)

    login_button = driver.find_element(
        By.CSS_SELECTOR, "button[type='submit']"
    )
    login_button.click()


def test_valid_login(driver):
    login(driver, USERNAME, PASSWORD)

    dashboard = WebDriverWait(driver, 20).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//h6[text()='Dashboard']")
        )
    )
    assert dashboard.is_displayed()


def test_invalid_password(driver):
    login(driver, USERNAME, "wrongpassword")

    error = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]")
        )
    )
    assert error.is_displayed()


def test_invalid_username(driver):
    login(driver, "wronguser", PASSWORD)

    error = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//p[contains(@class,'oxd-alert-content-text')]")
        )
    )
    assert error.is_displayed()


def test_empty_username(driver):
    login(driver, "", PASSWORD)

    error = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//span[contains(@class,'oxd-input-field-error-message')]")
        )
    )
    assert error.is_displayed()


def test_empty_password(driver):
    login(driver, USERNAME, "")

    error = WebDriverWait(driver, 15).until(
        EC.visibility_of_element_located(
            (By.XPATH, "//span[contains(@class,'oxd-input-field-error-message')]")
        )
    )
    assert error.is_displayed()
