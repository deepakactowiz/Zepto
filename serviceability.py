from DrissionPage import ChromiumPage
from fontTools.misc.cython import returns

def get_pl_data(driver,pincode):
    driver.get('https://www.zepto.com/search')
    driver.ele('text:Search').input("cake")
    driver.actions.key_down('ENTER')

    last_height = 0

    while True:
        driver.scroll.to_bottom()

        driver.wait(2)
        current_height = driver.run_js(
            'return document.body.scrollHeight'
        )

        if current_height == last_height:
            break

        last_height = current_height
    print("Reached end")


if __name__ == '__main__':

    driver = ChromiumPage()
    pincode ='380015'
    driver.get('https://www.zepto.com/')
    driver.ele('.u-flex u-items-center __4y7HY').click()
    driver.ele('xpath://div[@data-testid="address-search-input"]').click().input(pincode)

    count = len(driver.eles('xpath://div[@data-testid="address-search-item"]'))

    for i in range(count):
        try:
            # Re-open search UI
            driver.get('https://www.zepto.com/')
            driver.ele('.u-flex u-items-center __4y7HY').click()
            driver.ele('xpath://div[@data-testid="address-search-input"]').click().input(pincode)

            driver.wait(2)

            # Re-fetch elements
            addresses = driver.eles('xpath://div[@data-testid="address-search-item"]')

            if i >= len(addresses):
                break

            addresses[i].click(by_js=True)

            if driver.ele('text:Sit Tight! We’re Coming Soon!', timeout=3):
                print(f'Address {i+1}: Not serviceable')
            else:
                print(f'Address {i+1}: Serviceable')
                break


        except Exception as e:
            print(f'Address {i+1} Error: {e}')
    get_pl_data(driver,pincode)

