from datetime import datetime
import pyttsx3
import speech_recognition as sr

engine = pyttsx3.init()
engine.setProperty("rate", 175)

for voz in engine.getProperty("voices"):
    if "es" in voz.id.lower() or "spanish" in voz.name.lower():
        engine.setProperty("voice", voz.id)
        break

recognizer = sr.Recognizer()

def hablar(texto: str) -> None:
    print(f"Asistente: {texto}")
    engine.say(texto)
    engine.runAndWait()

def escuchar(idioma: str = "es-ES") -> str | None:
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        print("Escuchando...")
        audio = recognizer.listen(source, phrase_time_limit=8)

    try:
        texto = recognizer.recognize_google(audio, language=idioma)
        print(f"Tú: {texto}")
        return texto.lower()
    except sr.UnknownValueError:
        hablar("No te he entendido, ¿puedes repetir?")
    except sr.RequestError:
        hablar("No he podido conectar con el servicio de reconocimiento.")
    return None

def responder(comando: str) -> bool:
    if "salir" in comando or "adiós" in comando:
        hablar("Hasta luego.")
        return False
    if "hora" in comando:
        ahora = datetime.now().strftime("%H:%M")
        hablar(f"Son las {ahora}.")
    elif "hola" in comando:
        hablar("Hola, ¿en qué te ayudo?")
    else:
        hablar("Aún no tengo una acción configurada para eso.")
    return True


def main() -> None:
    hablar("Asistente listo.")
    activo = True
    while activo:
        comando = escuchar()
        if comando:
            activo = responder(comando)


if __name__ == "__main__":
    main()
