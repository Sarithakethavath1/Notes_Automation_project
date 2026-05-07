from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class NotesPage:

    def __init__(self, driver):

        self.driver = driver
        self.wait = WebDriverWait(driver, 20)

    def create_note(self, title, description):

        add_note = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[contains(text(),'Add Note')]"
                )
            )
        )

        add_note.click()

        title_input = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//input[@placeholder='Enter note title']"
                )
            )
        )

        description_input = self.wait.until(
            EC.visibility_of_element_located(
                (
                    By.XPATH,
                    "//textarea"
                )
            )
        )

        save_button = self.wait.until(
            EC.element_to_be_clickable(
                (
                    By.XPATH,
                    "//button[@type='submit']"
                )
            )
        )

        title_input.send_keys(title)

        description_input.send_keys(description)

        save_button.click()