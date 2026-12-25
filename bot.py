"""Bot opcional: responde a /start con un botón que abre el juego.
Solo usa la biblioteca estándar de Python.

Uso (Linux/Termux):
  export BOT_TOKEN="token de BotFather"
  export GAME_URL="https://tuusuario.github.io/juego/"
  python3 bot.py
"""
import json
import os
import time
import urllib.request

TOKEN = os.environ["BOT_TOKEN"]
GAME_URL = os.environ["GAME_URL"]


def api(method, **params):
    request = urllib.request.Request(
        f"https://api.telegram.org/bot{TOKEN}/{method}",
        data=json.dumps(params).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return json.load(response)["result"]


def handle(update):
    message = update.get("message") or {}
    if (message.get("text") or "").startswith("/start") and message["chat"]["type"] == "private":
        api("sendMessage", chat_id=message["chat"]["id"],
            text="Atrapa las estrellas y esquiva las rocas.",
            reply_markup={"inline_keyboard": [[{"text": "Jugar", "web_app": {"url": GAME_URL}}]]})


def main():
    offset = 0
    print("Bot en marcha. Ctrl+C para salir.")
    while True:
        try:
            for update in api("getUpdates", offset=offset, timeout=50):
                offset = update["update_id"] + 1
                try:
                    handle(update)
                except Exception as error:
                    print("No se pudo responder:", type(error).__name__)
        except KeyboardInterrupt:
            break
        except Exception as error:
            # No se imprime la URL para no exponer el token.
            print("Error de red:", type(error).__name__)
            time.sleep(5)


if __name__ == "__main__":
    main()
