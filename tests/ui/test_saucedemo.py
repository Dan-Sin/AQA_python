import pytest
from playwright.sync_api import expect


@pytest.mark.ui
def test_saucedemo_title(page):
    # Открываем сайт SauceDemo в текущей вкладке браузера
    page.goto("https://www.saucedemo.com/")

    # Проверяем заголовок вкладки браузера
    expect(page).to_have_title("Swag Labs")
