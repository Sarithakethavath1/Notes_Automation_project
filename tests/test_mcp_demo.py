from utils.mcp_utils import (
    generate_test_data,
    analyze_failure,
    suggest_locator
)



def test_mcp_demo():

    data = generate_test_data()

    print(data)

    assert "MCP_NOTE" in data["title"]



    failure = analyze_failure(
        "NoSuchElementException"
    )

    print(failure)

    assert "Locator issue" in failure



    locator = suggest_locator(
        "login_button"
    )

    print(locator)

    assert "login_button" in locator