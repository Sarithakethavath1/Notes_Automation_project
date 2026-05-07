import random
import string



def generate_test_data():

    random_text = ''.join(

        random.choices(

            string.ascii_uppercase,

            k=5
        )
    )

    return {

        "title": f"MCP_NOTE_{random_text}",

        "description": f"MCP Generated Description {random_text}"
    }



def analyze_failure(error_message):

    if "NoSuchElementException" in error_message:

        return "Locator issue detected"

    elif "TimeoutException" in error_message:

        return "Synchronization issue detected"

    elif "ElementNotInteractableException" in error_message:

        return "Element interaction issue detected"

    return "General Selenium failure"



def suggest_locator(locator_name):

    return f"Suggested stable locator for {locator_name}"