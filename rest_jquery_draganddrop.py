# Import required modules
import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# =========================================================
# Browser Initialization Fixture
# =========================================================
@pytest.fixture(scope="function")
def browser():
    """
    Initialize Chrome browser before test
    and close browser after test execution.
    """

    chrome_driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    chrome_driver.maximize_window()
    chrome_driver.implicitly_wait(5)

    yield chrome_driver

    chrome_driver.quit()


# =========================================================
# Utility Function
# =========================================================
def open_jquery_page(driver):
    """
    Launch the jQuery Droppable webpage.
    """

    driver.get("https://jqueryui.com/droppable/")


# =========================================================
# Utility Function
# =========================================================
def move_inside_frame(driver):
    """
    Switch Selenium control to iframe.
    """

    iframe_element = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, ".demo-frame")
        )
    )

    driver.switch_to.frame(iframe_element)


# =========================================================
# Utility Function
# =========================================================
def drag_item_to_target(driver):
    """
    Perform drag and drop action.
    """

    # Locate draggable box
    drag_box = driver.find_element(By.ID, "draggable")

    # Locate droppable area
    drop_box = driver.find_element(By.ID, "droppable")

    # Perform mouse action
    ActionChains(driver).drag_and_drop(
        drag_box,
        drop_box
    ).perform()


# =========================================================
# Positive Scenario
# =========================================================
@pytest.mark.positive
def test_verify_dragdrop_functionality(browser):
    """
    Verify whether drag and drop works successfully.
    """

    # Open application
    open_jquery_page(browser)

    # Enter iframe
    move_inside_frame(browser)

    # Execute drag and drop
    drag_item_to_target(browser)

    # Fetch updated text
    actual_message = browser.find_element(
        By.ID,
        "droppable"
    ).text

    # Validation
    assert actual_message == "Dropped!"


# =========================================================
# Negative Scenario
# =========================================================
@pytest.mark.negative
def test_validate_dragdrop_invalid_message(browser):
    """
    Validate drag and drop does not display invalid text.
    """

    # Open application
    open_jquery_page(browser)

    # Enter iframe
    move_inside_frame(browser)

    # Execute drag and drop
    drag_item_to_target(browser)

    # Capture resulting text
    actual_message = browser.find_element(
        By.ID,
        "droppable"
    ).text

    # Negative Assertion
    assert actual_message != "Drag Failed"