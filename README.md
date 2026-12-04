# Sprint_6

Автотесты учебного сервиса «Яндекс.Самокат» на Python, Selenium, Pytest и Allure.

## Подготовка

1. Установите Python 3.10+ и Mozilla Firefox.
2. Создайте и активируйте виртуальное окружение.
3. Установите зависимости: `py -m pip install -r requirements.txt`.

Selenium Manager скачает совместимый драйвер Firefox при первом запуске.

## Запуск

```powershell
py -m pytest -v --alluredir=allure-results
```

Просмотреть отчёт:

```powershell
allure serve allure-results
```