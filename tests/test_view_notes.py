from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

import time



def test_view_notes(driver):

    wait = WebDriverWait(driver, 40)

    driver.get(
        "https://practice.expandtesting.com/notes/app"
    )

    time.sleep(3)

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

    time.sleep(3)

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

    time.sleep(2)

    # PASSWORD

    password = wait.until(
        EC.visibility_of_element_located(
            (
                By.NAME,
                "password"
            )
        )
    )

    password.send_keys(
        "saritha122004"
    )

    time.sleep(2)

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

    time.sleep(6)

    # VIEW NOTES

    notes = wait.until(
        EC.presence_of_all_elements_located(
            (
                By.XPATH,
                "//div[contains(@class,'card')]"
            )
        )
    )

    print(
        f"TOTAL NOTES FOUND: {len(notes)}"
    )

    time.sleep(5)

    assert len(notes) > 0