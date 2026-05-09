import requests
import random
import time

TOKEN = "MTUwMjQ4MDgwNzYzMjE3OTIzMA.G1q8Ht.1Dvcnt3LhPxI2fsXv2nX0Sdw322cwWiATAlBhQ"
GUILD_ID = "692616779855429632"
USER_ID = "870823982969004042"

APODOS = [
    "Conchita rebalsada de leche",
    "Boncha",
    "C O N C H A",
    "Cnchts (laconcha)",
    "Concha",
    "VAGINA",
    "Concha arruinada",
    "PQ no concheamos??",
    "CHA CONCHA CHA CO",
    "Concha pinchada",
    "Conchita prime",
    "cnchts",
    "cnchts DeDe",
    "QuiCONCHA",
    "Don raconcha",
    "mknits (concha)",
    "chocholate",
    "Y mi concha",
    "Creampie vagina",
    "vagina anal",
    "Vagina DeDe",
    "Don cnchts",
    "Vagina premium", 
    "vgnts premium",
    "cnchts rota",
    "cnchts legendaria",
    "cnchts toda abierta",
    "cnchts reventada",
    "cnchts bien usada",
    "El Señor Conchits",
    "Don Raconcha",
    "Doña Vgnts",
    "La Bruja de la Vagina 71",
    "El Chavo del Concho",
    "QuicoNCHA",
    "Ñoñoncha",
    "Profesor Jirafales de vgnts",
    "Conchín Colorado",
    "Concha del barril",
    "Vgnts del 8",
    "La vecindad de las cnchts",
    "Conchita Florinda",
    "Vgnts del 8",
    "conchitalecheadita",
    "a conchear mi amor",
    "vagina calentita",
    "uretrita dilatada",
    "conchts de chocolate",
    "bomchita bamchito",
    "concheemosmiamor",
    "vaginitalubricadita",
    "concha rica",
    "comiendo concha tomando birra",
    "lecheadita"
]

def cambiar_apodo(apodo):
    url = f"https://discord.com/api/v10/guilds/{GUILD_ID}/members/{USER_ID}"

    headers = {
        "Authorization": f"Bot {TOKEN}",
        "Content-Type": "application/json"
    }

    data = {
        "nick": apodo
    }

    response = requests.patch(url, headers=headers, json=data)

    print(response.status_code)
    print(response.text)

    if response.status_code == 200:
        print(f"✅ Apodo cambiado a: {apodo}")

while True:
    cambiar_apodo(random.choice(APODOS))
    time.sleep(0.3)