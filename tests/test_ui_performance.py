import time



def test_ui_load_time(driver):

    start_time = time.time()

    driver.get(
        "https://practice.expandtesting.com/notes/app"
    )

    end_time = time.time()

    total_time = end_time - start_time

    print(
        f"UI LOAD TIME: {total_time} seconds"
    )

    assert total_time < 5