from selenium.webdriver.common.by import By

import time


def test_invalid_login(driver):

    driver.get(
        "https://practice.expandtesting.com/notes/app"
    )

    time.sleep(5)

    # CLICK LOGIN LINK

    login_link = driver.find_element(
        By.XPATH,
        "//a[contains(text(),'Login')]"
    )

    driver.execute_script(
        "arguments[0].click();",
        login_link
    )

    time.sleep(5)

    # INVALID EMAIL

    driver.find_element(
        By.NAME,
        "email"
    ).send_keys(
        "wrong@gmail.com"
    )

    # INVALID PASSWORD

    driver.find_element(
        By.NAME,
        "password"
    ).send_keys(
        "wrongpassword"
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

    time.sleep(5)

    print("INVALID LOGIN TEST COMPLETED")

    assert "Login" in driver.page_source