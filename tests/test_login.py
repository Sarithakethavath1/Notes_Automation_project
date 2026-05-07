from selenium.webdriver.common.by import By

from selenium.webdriver.support.ui import WebDriverWait

from selenium.webdriver.support import expected_conditions as EC

from utils.logger import setup_logger

from utils.helpers import remove_ads
from utils.helpers import take_screenshot


logger = setup_logger()


def test_login(driver):

    try:

        logger.info(
            "Test Started"
        )

        # OPEN APPLICATION

        driver.get(
            "https://practice.expandtesting.com/notes/app"
        )

        logger.info(
            "Application Opened"
        )

        remove_ads(driver)

        # CLICK LOGIN LINK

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

        login_button = WebDriverWait(
            driver,
            20
        ).until(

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

        logger.info(
            "Clicked Login Button"
        )

        # VALIDATE LOGIN SUCCESS

        logout_button = WebDriverWait(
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

        assert logout_button.is_displayed()

        logger.info(
            "Login Successful"
        )

        print(
            "LOGIN SUCCESSFUL"
        )

        # SCREENSHOT

        take_screenshot(
            driver,
            "login_success"
        )

    except Exception as e:

        logger.error(
            str(e)
        )

        take_screenshot(
            driver,
            "login_failure"
        )

        raise