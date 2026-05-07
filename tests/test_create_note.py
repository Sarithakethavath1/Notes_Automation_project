from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import time


def test_create_note(driver):

    wait = WebDriverWait(driver, 50)

    driver.get(
        "https://practice.expandtesting.com/notes/app"
    )

    time.sleep(3)

    # LOGIN LINK

    wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//a[contains(text(),'Login')]"
            )
        )
    ).click()

    time.sleep(3)

    # EMAIL

    wait.until(
        EC.visibility_of_element_located(
            (
                By.NAME,
                "email"
            )
        )
    ).send_keys(
        "sarithakethavath348@gmail.com"
    )

    # PASSWORD

    wait.until(
        EC.visibility_of_element_located(
            (
                By.NAME,
                "password"
            )
        )
    ).send_keys(
        "saritha122004"
    )

    # LOGIN BUTTON

    wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[@type='submit']"
            )
        )
    ).click()

    time.sleep(8)

    # ADD NOTE BUTTON

    wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[contains(text(),'Add Note')]"
            )
        )
    ).click()

    time.sleep(5)

    # TITLE

    title = wait.until(
        EC.visibility_of_element_located(
            (
                By.NAME,
                "title"
            )
        )
    )

    title.click()

    title.send_keys(
        "MCP_NOTE_GPHGL"
    )

    time.sleep(3)

    # DESCRIPTION

    description = wait.until(
        EC.presence_of_element_located(
            (
                By.NAME,
                "description"
            )
        )
    )

    driver.execute_script(
        "arguments[0].value='MCP Generated Description ABCDE';",
        description
    )

    time.sleep(3)

    # CREATE BUTTON

    create_button = wait.until(
        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[contains(text(),'Create')]"
            )
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        create_button
    )

    time.sleep(8)