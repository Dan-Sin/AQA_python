import pytest

import os

from dotenv import load_dotenv

from pages.login_page import LoginPage

from playwright.sync_api import expect

# Загружаем переменные из локального файла .env
load_dotenv()


@pytest.mark.ui
def test_successful_login(page):
    # Получаем логин из переменных окружения
    username = os.getenv("SAUCE_USERNAME")

    # Получаем пароль из переменных окружения
    password = os.getenv("SAUCE_PASSWORD")

    # Создаём объект страницы авторизации
    # и передаём ему текущую вкладку браузера
    login_page = LoginPage(page)

    # Открываем страницу авторизации SauceDemo
    login_page.open_login_page()
    # Вводим логин, пароль и нажимаем кнопку Login
    login_page.login(username, password)

    # Проверяем, что URL содержит путь к странице товаров
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")


@pytest.mark.ui
def test_locked_out_user(page):

    # Получаем пароль из переменных окружения
    password = os.getenv("SAUCE_PASSWORD")
    # Создаём объект страницы авторизации
    login_page = LoginPage(page)

    # Открываем страницу авторизации SauceDemo
    login_page.open_login_page()

    # Пытаемся войти под заблокированным пользователем
    login_page.login("locked_out_user", password)

    # Проверяем, что появилось сообщение о блокировке пользователя
    expect(
        page.get_by_text("Epic sadface: Sorry, this user has been locked out.")
    ).to_be_visible()
