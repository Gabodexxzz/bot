import re
import unicodedata
from difflib import SequenceMatcher

from botbuilder.core import ActivityHandler, TurnContext
from botbuilder.schema import ChannelAccount

from app.data.faq_data import FAQ_ENTRIES, FALLBACK_ANSWER, SUGGESTION_INTRO


def _normalize_text(text: str) -> str:
    text = text.lower().strip()
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text


def _score_entry(message: str, entry) -> float:
    message_norm = _normalize_text(message)
    keyword_hits = 0
    for keyword in entry["keywords"]:
        if _normalize_text(keyword) in message_norm:
            keyword_hits += 1

    similarity = SequenceMatcher(None, message_norm, _normalize_text(entry["question"])).ratio()

    # Weight keywords higher to favor intent matches
    return keyword_hits * 2.0 + similarity


def _find_best_answers(message: str):
    scored = []
    for entry in FAQ_ENTRIES:
        scored.append((entry, _score_entry(message, entry)))

    scored.sort(key=lambda x: x[1], reverse=True)
    return scored


class FaqBot(ActivityHandler):
    _CONTACT_FOOTER = "Contacto: migracion.microsoft@mundotelecomunicaciones.cl"

    async def on_message_activity(self, turn_context: TurnContext):
        text = turn_context.activity.text or ""
        scored = _find_best_answers(text)

        best_entry, best_score = scored[0]
        if best_score >= 2.2:
            await turn_context.send_activity(f"{best_entry['answer']}\n\n{self._CONTACT_FOOTER}")
            return

        suggestions = [entry["question"] for entry, score in scored[:3]]
        suggestion_text = SUGGESTION_INTRO + "\n- " + "\n- ".join(suggestions)
        await turn_context.send_activity(
            f"{FALLBACK_ANSWER}\n\n{suggestion_text}\n\n{self._CONTACT_FOOTER}"
        )

    async def on_members_added_activity(
        self,
        members_added: [ChannelAccount],
        turn_context: TurnContext,
    ):
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity(
                    "Hola, soy el bot de ayuda de migración Google → Microsoft. "
                    "Pregúntame por archivos, correo, Teams, OneDrive o SharePoint."
                )
