from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.support.ui import WebDriverWait


APP_PACKAGE = "com.google.android.calculator"


def app_id(value):
    return f"{APP_PACKAGE}:id/{value}"


def wait_for_element(driver, element_id, timeout=10):
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((AppiumBy.ID, app_id(element_id)))
    )


def tap(driver, element_id):
    wait_for_element(driver, element_id).click()


def get_optional_element(driver, element_id):
    try:
        return driver.find_element(AppiumBy.ID, app_id(element_id))
    except NoSuchElementException:
        return None


def read_result(driver):
    """
    Different emulator versions show the answer in different fields.
    Try the common result ids first, then fall back to formula.
    """
    for element_id in ("result_final", "result_preview", "formula"):
        element = get_optional_element(driver, element_id)
        if element is None:
            continue

        for value in (element.text, element.get_attribute("text"), element.get_attribute("content-desc")):
            if value and value not in ("No result", "No formula"):
                return value

    return ""


def test_calculator_complex_operation(driver):
    """
    (25 + 15) x 3 - 10 = 110
    """
    wait_for_element(driver, "digit_2")

    tap(driver, "digit_2")
    tap(driver, "digit_5")
    tap(driver, "op_add")
    tap(driver, "digit_1")
    tap(driver, "digit_5")
    tap(driver, "eq")

    tap(driver, "op_mul")
    tap(driver, "digit_3")
    tap(driver, "eq")

    tap(driver, "op_sub")
    tap(driver, "digit_1")
    tap(driver, "digit_0")
    tap(driver, "eq")

    result = WebDriverWait(driver, 10).until(lambda current_driver: read_result(current_driver))

    assert result.replace(",", "") == "110"

    tap(driver, "clr")

    formula_field = driver.find_element(
        AppiumBy.ID,
        app_id("formula"),
    )
    assert formula_field.get_attribute("content-desc") == "No formula"
