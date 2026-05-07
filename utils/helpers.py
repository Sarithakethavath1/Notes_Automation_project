def remove_ads(driver):

    driver.execute_script("""

    let iframes = document.querySelectorAll('iframe');

    iframes.forEach(frame => frame.remove());

    let ads = document.querySelectorAll(
    '.adsbygoogle, ins, [id*=ad], [class*=ad]'
    );

    ads.forEach(ad => ad.remove());

    """)


def take_screenshot(driver, name):

    driver.save_screenshot(
        f"screenshots/{name}.png"
    )