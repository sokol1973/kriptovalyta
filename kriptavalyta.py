import requests
import json
from tkinter import *
from tkinter import messagebox as mb





window = Tk()
window.title("Курсы обмена криптовал")
window.geometry("360x200")

Label(text="Введите код валюты").pack(padx=10,pady=10)

entry = Entry()
entry.pack(padx=10,pady=10)

Button(text="Получить курс обмена к доллару",command = exchange).pack(padx=10,pady=10)

url = "https://api.coingecko.com/api/v3/simple/price"
params = {
    "ids": "bitcoin,ethereum,solana,dogecoin,cardano",  # нужные id через запятую
    "vs_currencies": "usd,eur,rub"  # нужные валюты через запятую
}
headers = {"accept": "application/json"}

response = requests.get(url, headers=headers, params=params)


p = pprint.PrettyPrinter(indent=4)
p.pprint(response.text)

window.mainloop()