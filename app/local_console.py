import asyncio

from botbuilder.core import MessageFactory
from botbuilder.core.adapters import TestAdapter

from app.bots.faq_bot import FaqBot


async def _run_console():
    bot = FaqBot()
    adapter = TestAdapter(lambda context: bot.on_turn(context))

    print("Modo consola. Escribe una pregunta y presiona Enter. Escribe 'salir' para terminar.")
    while True:
        text = input("> ").strip()
        if text.lower() in {"salir", "exit", "quit"}:
            break

        await adapter.receive_activity(MessageFactory.text(text))
        response = adapter.get_next_activity()
        if response and response.text:
            print(response.text)
        else:
            print("(Sin respuesta)")


if __name__ == "__main__":
    asyncio.run(_run_console())
