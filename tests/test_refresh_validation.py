from selenium.webdriver.common.by import By

import time


def test_refresh_validation(driver):

    driver.get(
        "https://practice.expandtesting.com/notes/app"
    )

    time.sleep(5)

    # CLICK LOGIN

    login_link = driver.find_element(
        By.XPATH,
        "//a[contains(text(),'Login')]"
    )

    driver.execute_script(
        "arguments[0].click();",
        login_link
    )

    time.sleep(5)

    # EMAIL

    driver.find_element(
        By.NAME,
        "email"
    ).send_keys(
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

    login_button = driver.find_element(
        By.XPATH,
        "//button[@type='submit']"
    )

    driver.execute_script(
        "arguments[0].click();",
        login_button
    )

    time.sleep(8)

    # REFRESH PAGE

    driver.refresh()

    time.sleep(5)

    print("REFRESH VALIDATION COMPLETED")

    assert "Logout" in driver.page_source