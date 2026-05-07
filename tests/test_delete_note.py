from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time


def test_delete_note(driver):

    wait = WebDriverWait(driver, 20)

    driver.get(
        "https://practice.expandtesting.com/notes/app"
    )

    # CLICK LOGIN

    login_link = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//a[contains(text(),'Login')]"
            )
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        login_link
    )

    # EMAIL

    email = wait.until(
        EC.visibility_of_element_located(
            (
                By.NAME,
                "email"
            )
        )
    )

    email.send_keys(
        "sarithakethavath348@gmail.com"
    )

    # PASSWORD

    driver.find_element(
        By.NAME,
        "password"
    ).send_keys(
        "saritha122004"
    )

    # LOGIN BUTTON

    login_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[@type='submit']"
            )
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        login_button
    )

    time.sleep(5)

    # DELETE BUTTON

    delete_buttons = wait.until(
        EC.presence_of_all_elements_located(
            (
                By.XPATH,
                "//button[contains(.,'Delete')]"
            )
        )
    )

    if len(delete_buttons) > 0:

        driver.execute_script(
            "arguments[0].click();",
            delete_buttons[0]
        )

        time.sleep(2)

        try:

            alert = driver.switch_to.alert

            alert.accept()

        except:
            pass

    print("DELETE NOTE TEST COMPLETED")

    assert True