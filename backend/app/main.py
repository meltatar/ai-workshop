from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from . import models
from . import database
from typing import Optional
import random
from pydantic import BaseModel


app = FastAPI(title="AI Word Practice - Backend (dev)")

app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

# initialize DB
database.init_db()

SAMPLE_WORDS = [
    {"word": "serene", "definition": "calm, peaceful, and untroubled", "example": "She felt serene after the meditation session.", "level": "B2"},
    {"word": "elated", "definition": "very happy and excited", "example": "He was elated by the news of his promotion.", "level": "B1"},
    {"word": "diligent", "definition": "showing care in one's work or duties", "example": "A diligent student completes assignments on time.", "level": "B2"},
    {"word": "abundant", "definition": "existing or available in large quantities", "example": "The region is abundant in natural resources.", "level": "B1"},
    {"word": "meticulous", "definition": "showing great attention to detail; very careful and precise", "example": "Her notes were meticulous and well-organized.", "level": "C1"},
    {"word": "vivid", "definition": "producing powerful feelings or strong, clear images in the mind", "example": "He gave a vivid description of his travels.", "level": "B2"},
    {"word": "reluctant", "definition": "unwilling and hesitant; disinclined", "example": "She was reluctant to try the new dish.", "level": "B1"},
    {"word": "inevitable", "definition": "certain to happen; unavoidable", "example": "It was inevitable that they would meet again.", "level": "B2"},
    {"word": "versatile", "definition": "able to adapt or be adapted to many different functions or activities", "example": "This tool is very versatile in the kitchen.", "level": "B2"},
    {"word": "ambiguous", "definition": "open to more than one interpretation; not having one obvious meaning", "example": "His answer was ambiguous and confusing.", "level": "C1"},
    {"word": "cautious", "definition": "careful to avoid potential problems or dangers", "example": "He is always cautious when driving at night.", "level": "B1"},
    {"word": "contemplate", "definition": "to think about something deeply and at length", "example": "She likes to contemplate the meaning of life.", "level": "B2"},
    {"word": "emerge", "definition": "to come into view or become exposed", "example": "The sun began to emerge from behind the clouds.", "level": "B1"},
    {"word": "fluctuate", "definition": "to rise and fall irregularly in number or amount", "example": "Prices fluctuate depending on the season.", "level": "B2"},
    {"word": "gratitude", "definition": "the quality of being thankful; readiness to show appreciation", "example": "He expressed his gratitude for their help.", "level": "B1"},
    {"word": "hostile", "definition": "unfriendly; antagonistic", "example": "The crowd was hostile to the new policy.", "level": "B2"},
    {"word": "imminent", "definition": "about to happen", "example": "A storm was imminent as the sky darkened.", "level": "B2"},
    {"word": "jeopardize", "definition": "to put someone or something into a situation in which there is a danger of loss, harm, or failure", "example": "His actions could jeopardize the whole project.", "level": "C1"},
    {"word": "keen", "definition": "having or showing eagerness or enthusiasm", "example": "She is very keen to start her new job.", "level": "B1"},
    {"word": "legitimate", "definition": "conforming to the law or to rules; valid or acceptable", "example": "They raised a legitimate concern about safety.", "level": "B2"},
    {"word": "mandatory", "definition": "required by law or rules; compulsory", "example": "Wearing a helmet is mandatory in this area.", "level": "B2"},
    {"word": "notorious", "definition": "famous or well known, typically for some bad quality or deed", "example": "The city is notorious for its traffic jams.", "level": "C1"},
    {"word": "obsolete", "definition": "no longer produced or used; out of date", "example": "Typewriters are now considered obsolete.", "level": "B2"},
    {"word": "plausible", "definition": "seeming reasonable or probable", "example": "Her explanation sounded plausible.", "level": "B2"},
    {"word": "quaint", "definition": "attractively unusual or old-fashioned", "example": "They stayed in a quaint little cottage.", "level": "B2"},
    {"word": "reluctant", "definition": "unwilling and hesitant; disinclined", "example": "He was reluctant to leave the party early.", "level": "B1"},
    {"word": "scrutinize", "definition": "to examine or inspect closely and thoroughly", "example": "The documents were scrutinized by the lawyer.", "level": "C1"},
    {"word": "tedious", "definition": "too long, slow, or dull; tiresome or monotonous", "example": "Filling out forms can be a tedious task.", "level": "B2"},
    {"word": "unanimous", "definition": "fully in agreement", "example": "The decision was unanimous among the members.", "level": "B2"},
    {"word": "vulnerable", "definition": "susceptible to physical or emotional attack or harm", "example": "Children are especially vulnerable to disease.", "level": "B2"},
    {"word": "withdraw", "definition": "to remove or take away something from a particular place or position", "example": "She decided to withdraw her application.", "level": "B1"},
    {"word": "yearn", "definition": "to have an intense feeling of longing for something", "example": "He yearned for a holiday by the sea.", "level": "B2"},
]


class PracticeResponse(BaseModel):
    word: str
    definition: str
    example_sentence: str
    level: str
    quiz: dict


@app.get("/practice", response_model=PracticeResponse)
def get_practice(level: Optional[str] = None):
    choice = None
    if level:
        filtered = [w for w in SAMPLE_WORDS if w["level"].lower() == level.lower()]
        if filtered:
            choice = random.choice(filtered)
    if not choice:
        choice = random.choice(SAMPLE_WORDS)

    options = [choice["definition"]]
    decoys = [w["definition"] for w in SAMPLE_WORDS if w["word"] != choice["word"]]
    random.shuffle(decoys)
    while len(options) < 4 and decoys:
        options.append(decoys.pop())
    random.shuffle(options)

    # persist word
    from sqlmodel import Session
    with Session(database.engine) as session:
        db_word = models.Word(word=choice["word"], definition=choice["definition"], example_sentence=choice["example"], level=choice["level"])
        session.add(db_word)
        session.commit()
        session.refresh(db_word)

    quiz = {"question": f"Which definition matches '{choice['word']}'?", "options": options, "correct_answer": choice["definition"]}
    return {"word": choice["word"], "definition": choice["definition"], "example_sentence": choice["example"], "level": choice["level"], "quiz": quiz}
