import requests
from bs4 import BeautifulSoup
import datetime

today = datetime.date.today()
time = datetime.datetime.now().time()


with open("daily_report.txt", "a", encoding="utf-8") as report:

    report.write("\n")
    report.write("-" * 100 + "\n")
    report.write(f"Отчёт за: {today}, {time}\n")
    #Хабр
    try:

        print("Актуальные новости")
        report.write("Актуальные новости\n")

        url = "https://habr.com/ru/news/top"
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            print(f"Ошибка! Статус: {response.status_code}")
            report.write(f"Ошибка! Статус: {response.status_code}")
            exit()

        soup = BeautifulSoup(response.text, "html.parser")

        titles = soup.find_all("h2", class_="tm-title tm-title_h2")

        for i, title in enumerate(titles[:20], 1):
            text = title.get_text(strip=True)
            print(f"{i}. {text}")
            report.write(f"{i}. {text}\n")

    except Exception as e:
        error_msg = f"Ошибка при загрузке новостей: {e}\n"
        print(error_msg)
        report.write(error_msg)

    print("-"*100)
    report.write("-"*100 + "\n")
    #Валюты
    try:
        print("Актуальный курс валюты\n")
        report.write("\n")
        report.write("Актуальный курс валюты\n")

        url = "https://www.cbr.ru/currency_base/daily/"
        headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}

        response = requests.get(url, headers=headers)

        if response.status_code != 200:
            print(f"Ошибка! Статус: {response.status_code}")
            report.write(f"Ошибка! Статус: {response.status_code}\n")
            exit()

        soup = BeautifulSoup(response.text, "html.parser")

        table = soup.find("table", class_="data")

        interesting = ["USD", "EUR", "CNY"]

        if table:
            rows = table.find_all("tr")

            for row in rows:
                cols = row.find_all("td")
                if len(cols) >= 5:
                    char_code = cols[1].text.strip()

                    if char_code in interesting:
                        currency = cols[3].text.strip()
                        unit = cols[2].text.strip()
                        rate = cols[4].text.strip()
                        print(f"{char_code} | {currency} | {unit} ед. = {rate} ₽")
                        report.write(f"{char_code} | {currency} | {unit} ед. = {rate} ₽\n")
        else:
            print("Таблица не найдена")
            report.write("Таблица не найдена\n")

    except Exception as e:
        error_msg = f"Ошибка при загрузке курса валют: {e}\n"
        print(error_msg)
        report.write(error_msg)

    print("-"*100)
    report.write("-"*100 + "\n")
    #Погода
    try:
        print("О погоде")
        report.write("\n")
        report.write("О погоде\n")

        lat = 44.5888
        lon = 33.5224


        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true&wind_speed_unit=ms&current=precipitation,relative_humidity_2m,weather_code"

        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()

            weather = data["current_weather"]
            print(f"Температура: {weather['temperature']}°C")
            print(f"Скорость ветра: {weather['windspeed']} м/с")
            print(f"Код погоды: {weather['weathercode']}")

            report.write(f"Температура: {weather['temperature']}°C\n")
            report.write(f"Скорость ветра: {weather['windspeed']} м/с\n")
            report.write(f"Код погоды: {weather['weathercode']}\n")


            if weather['weathercode'] == 3:
                print("Пасмурно")
                report.write(("Пасмурно\n"))
            elif weather['weathercode'] == 2:
                print("Переменная облачность")
                report.write(("Переменная облачность\n"))
            elif weather['weathercode'] == 1:
                print("Ясно")
                report.write(("Ясно\n"))
            elif weather['weathercode'] == 0:
                print("Ясно")
                report.write(("Ясно\n"))
            elif weather['weathercode'] == 45 or weather['weathercode'] == 48:
                print("Туман")
                report.write("Туман\n")
            elif weather['weathercode'] == 51 or weather['weathercode'] == 53 or weather['weathercode'] == 55:
                print("Морось")
                report.write(("Морось\n"))
            elif weather['weathercode'] == 63 or weather['weathercode'] == 65 or weather['weathercode'] == 61:
                print("Дождь")
                report.write(("Дождь\n"))
            elif weather['weathercode'] == 71 or weather['weathercode'] == 73 or weather['weathercode'] == 75:
                print("Снег")
                report.write(("Снег\n"))
            elif weather['weathercode'] == 80 or weather['weathercode'] == 81 or weather['weathercode'] == 82:
                print("Ливни")
                report.write(("Ливни\n"))
            elif weather['weathercode'] == 95:
                print("Гроза")
                report.write(("Гроза\n"))
            else:
                print("Неизвестный код погоды")
                report.write("Неизвестный код погоды\n")

        else:
            print(f"Ошибка: {response.status_code}")
            report.write(f"Ошибка: {response.status_code}\n")
    except Exception as e:
        error_msg = f"Ошибка при загрузке погоды: {e}\n"
        print(error_msg)
        report.write(error_msg)
    report.write("-" * 100)
    report.write("\n")

