class LoginPage:
    def __init__(self, page):
        # Сохраняем вкладку браузера внутри объекта LoginPage
        self.page = page

    def open_login_page(self):
        # Открываем страницу авторизации SauceDemo
        self.page.goto("https://www.saucedemo.com/")

    def fill_username(self, username):
        # Находим поле по подсказке Username и вводим логин
        self.page.get_by_placeholder("Username").fill(username)

    def fill_password(self, password):
        # Находим поле Password по подсказке и вводим переданный пароль
        self.page.get_by_placeholder("Password").fill(password)

    def click_login_button(self):
        # Находим кнопку Login по роли и имени и нажимаем её
        self.page.get_by_role("button", name="login").click()

    def login(self, username, password):
        # Вводим переданный логин
        self.fill_username(username)
        # Вводим переданный пароль
        self.fill_password(password)
        # Нажимаем кнопку входа
        self.click_login_button()
