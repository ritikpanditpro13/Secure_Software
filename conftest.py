
import pytest
import time
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

INTRO_SHOWN = False


@pytest.fixture
def driver():
    global INTRO_SHOWN

    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument(
        "--autoplay-policy=no-user-gesture-required"
    )

    browser = webdriver.Chrome(options=options)
    browser.maximize_window()

    # Show intro once before the first test
    if not INTRO_SHOWN:
        intro_path = Path(__file__).parent / "intro.html"

        browser.get(intro_path.resolve().as_uri())

        time.sleep(5)

        INTRO_SHOWN = True

    yield browser

    time.sleep(3)
    browser.quit()
