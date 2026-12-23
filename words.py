"""Word list for Wort-Duell."""

from dataclasses import dataclass

@dataclass(frozen=True)
class Word:
    english: str
    german: str
    category: str = "general"


WORDS: list[Word] = [
    Word("house", "das Haus", "noun"),
    Word("water", "das Wasser", "noun"),
    Word("city", "die Stadt", "noun"),
    Word("bread", "das Brot", "noun"),
    Word("book", "das Buch", "noun"),
    Word("milk", "die Milch", "noun"),
    Word("time", "die Zeit", "noun"),
    Word("chair", "der Stuhl", "noun"),
    Word("table", "der Tisch", "noun"),
    Word("decision", "die Entscheidung", "abstract"),
    Word("development", "die Entwicklung", "abstract"),
    Word("responsibility", "die Verantwortung", "abstract"),
    Word("question", "die Frage", "abstract"),
    Word("mistake", "der Fehler", "abstract"),
    Word("work", "die Arbeit", "abstract"),
    Word("trip", "die Reise", "abstract"),
    Word("help", "die Hilfe", "abstract"),
    Word("answer", "die Antwort", "abstract"),
    Word("application", "die Bewerbung", "job"),
    Word("reason", "der Grund", "abstract"),
    Word("success", "der Erfolg", "abstract"),
    Word("behavior", "das Verhalten", "abstract"),
    Word("agreement", "die Vereinbarung", "abstract"),
    Word("challenge", "die Herausforderung", "abstract"),
    Word("result", "das Ergebnis", "abstract"),
    Word("goal", "das Ziel", "abstract"),
    Word("message", "die Nachricht", "abstract"),
    Word("key", "der Schlüssel", "noun"),
    Word("meeting", "das Treffen", "job"),
    Word("gift", "das Geschenk", "noun"),
    Word("dream", "der Traum", "abstract"),
    Word("language", "die Sprache", "abstract"),
    Word("rule", "die Regel", "abstract"),
]