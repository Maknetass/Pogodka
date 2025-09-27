import requests

api_key = '8c03d7c45617238e6c4d92575aa02e4c'
city = 'tver'
url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ru'

try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    temperature = data['main']['temp']
    description = data['weather'][0]['description']
    humidity = data['main']['humidity']

    print(f"Погода в {city}: {description}, температура {temperature}°C, влажность {humidity}%")
except requests.exceptions.RequestException as e:
    print("Ошибка при запросе к API OpenWeather:", e)
except KeyError:
    print("Ошибка обработки данных ответа API.")
