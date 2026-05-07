from selenium.common.exceptions import NoSuchElementException



def find_element_safe(driver, locators):

    for locator in locators:

        try:

            return driver.find_element(*locator)

        except NoSuchElementException:

            continue

    raise NoSuchElementException(
        "Element not found using provided locators"
    )