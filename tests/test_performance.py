import time

import requests



def test_api_response_time():

    start_time = time.time()

    response = requests.get(
        "https://practice.expandtesting.com/notes/api/health-check"
    )

    end_time = time.time()

    total_time = end_time - start_time

    print(
        f"API RESPONSE TIME: {total_time} seconds"
    )

    assert response.status_code == 200

    assert total_time < 3