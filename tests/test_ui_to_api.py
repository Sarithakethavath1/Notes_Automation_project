import requests

from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from utils.helpers import remove_ads
from utils.logger import setup_logger


logger = setup_logger()


def test_ui_to_api(driver):

    note_title = (
        "UI API Validation"
    )

    logger.info(
        "UI TO API Test Started"
    )

    # OPEN APPLICATION

    driver.get(
        "https://practice.expandtesting.com/notes/app"
    )

    remove_ads(driver)

    # CLICK LOGIN

    login_link = WebDriverWait(
        driver,
        20
    ).until(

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

    logger.info(
        "Clicked Login Link"
    )

    # EMAIL

    email = WebDriverWait(
        driver,
        20
    ).until(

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

    logger.info(
        "Email Entered"
    )

    # PASSWORD

    password = driver.find_element(
        By.NAME,
        "password"
    )

    password.send_keys(
        "saritha122004"
    )

    logger.info(
        "Password Entered"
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

    # WAIT FOR HOME PAGE

    WebDriverWait(
        driver,
        20
    ).until(

        EC.visibility_of_element_located(
            (
                By.XPATH,
                "//button[contains(text(),'Logout')]"
            )
        )
    )

    logger.info(
        "Login Successful"
    )

    # CLICK ADD NOTE

    add_note = WebDriverWait(
        driver,
        20
    ).until(

        EC.element_to_be_clickable(
            (
                By.XPATH,
                "//button[contains(.,'Add Note')]"
            )
        )
    )

    driver.execute_script(
        "arguments[0].click();",
        add_note
    )

    logger.info(
        "Clicked Add Note"
    )

    # TITLE

    title = WebDriverWait(
        driver,
        20
    ).until(

        EC.visibility_of_element_located(
            (
                By.NAME,
                "title"
            )
        )
    )

    title.send_keys(
        note_title
    )

    # DESCRIPTION

    description = driver.find_element(
        By.TAG_NAME,
        "textarea"
    )

    description.send_keys(
        "UI to API Validation Testing"
    )

    logger.info(
        "Entered Note Details"
    )

    # CREATE BUTTON

    create_button = driver.find_element(
        By.XPATH,
        "//button[contains(.,'Create')]"
    )

    driver.execute_script(
        "arguments[0].click();",
        create_button
    )

    logger.info(
        "Clicked Create Button"
    )

    # VALIDATE NOTE IN UI

    WebDriverWait(
        driver,
        20
    ).until(

        EC.visibility_of_element_located(
            (
                By.XPATH,
                f"//*[contains(text(),'{note_title}')]"
            )
        )
    )

    print(
        "NOTE CREATED IN UI"
    )

    logger.info(
        "Note Created In UI"
    )

    # ---------------- API VALIDATION ----------------

    login_url = (
        "https://practice.expandtesting.com/notes/api/users/login"
    )

    login_payload = {
        "email": "sarithakethavath348@gmail.com",
        "password": "saritha122004"
    }

    login_response = requests.post(
        login_url,
        json=login_payload
    )

    token = (
        login_response.json()["data"]["token"]
    )

    headers = {
        "x-auth-token": token
    }

    notes_url = (
        "https://practice.expandtesting.com/notes/api/notes"
    )

    notes_response = requests.get(
        notes_url,
        headers=headers
    )

    notes_data = notes_response.json()

    # VALIDATE NOTE EXISTS IN API

    assert note_title in str(notes_data)

    logger.info(
        "UI TO API VALIDATION SUCCESSFUL"
    )

    print(
        "UI TO API VALIDATION SUCCESSFUL"
    )