
import os

from flask import Flask, render_template, jsonify

app = Flask(__name__)

app.config["JSON_AS_ASCII"] = False


# ==========================================================
# MUIGAI EXPERIENCE
# Each poem is divided into individual reading passages.
# JavaScript reveals one passage at a time.
# ==========================================================

POEMS = [
    {
        "id": 1,
        "number": "I",
        "title": "The Way You Found Me",
        "subtitle": "An ode to the unexpected beauty of you.",
        "theme": "discovery",
        "intro": "Some people find their way into your life. Others find their way into your soul.",
        "sections": [
            [
                "There are people who walk into a room,",
                "and there are people who somehow walk into your soul.",
                "You, Muigai, did something neither of those words",
                "could quite explain."
            ],
            [
                "Perhaps it began with your eyes,",
                "those beautiful windows that hold a thousand conversations",
                "without necessarily uttering a single word.",
                "There was something about the way you looked,",
                "something that made an ordinary glance",
                "feel like an introduction to a thousand unspoken things."
            ],
            [
                "Or perhaps it was your nature,",
                "that unwavering spirit,",
                "that beautifully uncompromising way of being yourself.",
                "You don't seem like someone who bends",
                "just to fit into the expectations of the world.",
                "And there is something incredibly beautiful",
                "about a woman who knows her shape",
                "even when the world keeps offering her different moulds."
            ],
            [
                "And yes, I noticed your slender silhouette,",
                "the elegance in the way you carry yourself,",
                "the little details that make my eyes linger",
                "a moment longer than they probably should."
            ],
            [
                "But somewhere between admiring your beauty",
                "and enjoying your company,",
                "something unexpected happened.",
                "",
                "I started noticing the things that cannot be captured in photographs."
            ],
            [
                "The way conversations with you",
                "can make time forget its responsibilities.",
                "The way your presence can soften an otherwise ordinary day.",
                "The way even the simplest exchange",
                "can leave me smiling long after it has ended."
            ],
            [
                "I began to look forward to your words,",
                "your thoughts, your laughter,",
                "even the little silences between our conversations.",
                "",
                "And somewhere in all that simplicity,",
                "you became extraordinary to me."
            ],
            [
                "I don't know which moment my heart chose you,",
                "because it wasn't a grand declaration,",
                "no thunder, no fireworks, no dramatic announcement.",
                "",
                "It was quieter than that."
            ],
            [
                "Like dawn finding its way through a sleeping room.",
                "Like a familiar song discovering a new listener.",
                "Like a flower opening without asking the sun to notice.",
                "",
                "I simply found myself caring."
            ],
            [
                "You became more than someone I wanted to look at.",
                "You became someone I wanted to understand.",
                "",
                "More than someone I wanted to spend time with.",
                "You became someone whose presence I genuinely cherish."
            ],
            [
                "And if I ever struggle to explain what makes you special,",
                "perhaps it is because the most beautiful things",
                "are not always understood through explanations.",
                "",
                "Some are simply felt.",
                "",
                "And Muigai, you are felt."
            ]
        ]
    },

    {
        "id": 2,
        "number": "II",
        "title": "To The Girl Behind The Walls",
        "subtitle": "A gentle conversation with the parts of you that learned to hide.",
        "theme": "healing",
        "intro": "For the battles you never speak about, and the heart that deserves gentleness.",
        "sections": [
            [
                "I wonder how many storms",
                "you have had to survive without an umbrella.",
                "",
                "How many nights you have had to convince yourself",
                "that tomorrow would be kinder,",
                "how many disappointments you have had to swallow",
                "because explaining the hurt",
                "would only mean reliving it."
            ],
            [
                "I wonder how many times",
                "you handed someone the delicate pieces of your heart,",
                "only to watch them treat your vulnerability",
                "like something they could afford to mishandle.",
                "",
                "Perhaps that is how the walls began."
            ],
            [
                "One broken promise at a time.",
                "One betrayal after another.",
                "One goodbye that arrived without warning.",
                "One person too many who taught you",
                "that affection and intention are not always the same thing."
            ],
            [
                "And eventually,",
                "you learned to keep certain doors closed.",
                "",
                "You learned that silence could be protection,",
                "distance could be defence,",
                "and expecting less could sometimes hurt less",
                "than believing in something beautiful",
                "only to watch it disappear."
            ],
            [
                "Perhaps you have become your own shelter",
                "because too many places that promised warmth",
                "eventually became cold."
            ],
            [
                "But listen, beautiful soul:",
                "",
                "I hope you never mistake the walls you built to survive",
                "for the limits of the love you deserve.",
                "",
                "You are not a difficult person",
                "because you have learned to be careful."
            ],
            [
                "You are not cold",
                "because you no longer give everyone access",
                "to the warmest parts of you.",
                "",
                "You are not broken beyond repair",
                "because some people were careless",
                "with something they should have treasured."
            ],
            [
                "And you do not have to apologise",
                "for the versions of yourself",
                "that emerged simply because you were trying to survive."
            ],
            [
                "I know there are battles",
                "whose names you may never tell me.",
                "There are memories you may not wish to revisit,",
                "there are wounds that may not have visible scars,",
                "and there are feelings you might not yet know",
                "how to put into words."
            ],
            [
                "I won't demand a map",
                "to places in your heart you are still afraid to visit.",
                "",
                "I won't interrogate your silence",
                "or turn your need for space into a personal rejection."
            ],
            [
                "I would rather learn the language of your quiet",
                "than force you to speak a language",
                "your wounds have temporarily forgotten."
            ],
            [
                "And when you choose to work on yourself,",
                "I hope you understand that I don't see it",
                "as a reason to stand further away.",
                "",
                "I see it as a journey worth respecting."
            ],
            [
                "You don't have to arrive at some perfectly healed destination",
                "before you deserve companionship.",
                "",
                "You don't have to become an easier version of yourself",
                "to be worthy of genuine affection."
            ],
            [
                "You can be a work in progress",
                "and still be a masterpiece in someone's eyes."
            ],
            [
                "I am not looking for a woman",
                "who has never been hurt.",
                "",
                "I am interested in the woman",
                "who exists beyond everything that hurt her."
            ],
            [
                "The woman with dreams still waiting to bloom,",
                "laughter still waiting to escape,",
                "beautiful thoughts still waiting to be shared,",
                "and a heart that deserves to experience",
                "something other than disappointment."
            ],
            [
                "I don't want to be another chapter",
                "where you learn how painful love can become.",
                "",
                "I would love to be part of the story",
                "where you finally discover",
                "that tenderness can exist without a hidden price."
            ]
        ]
    },

    {
        "id": 3,
        "number": "III",
        "title": "If Love Ever Feels Safe Again",
        "subtitle": "A promise I would rather demonstrate than merely recite.",
        "theme": "promise",
        "intro": "Not another promise to be believed blindly. A love to be demonstrated.",
        "sections": [
            [
                "If love ever feels safe again,",
                "I hope it feels a little like this:",
                "",
                "Not a battlefield where you must defend your worth,",
                "not a courtroom where every emotion needs an explanation,",
                "not a guessing game where affection disappears",
                "and you are left questioning what you did wrong."
            ],
            [
                "But a quiet place.",
                "",
                "A place where your name is spoken with affection,",
                "where your feelings are treated with consideration,",
                "where your vulnerability is never turned into ammunition,",
                "and where your heart doesn't have to stay awake",
                "wondering whether tomorrow will bring another disappointment."
            ],
            [
                "I want to love you without making love feel like labour.",
                "",
                "To show up without keeping score.",
                "To listen without preparing a defence.",
                "To communicate without making silence a weapon.",
                "To disagree without disrespect.",
                "To reassure without making you feel needy",
                "for wanting to know that you matter."
            ],
            [
                "I want my consistency to become familiar,",
                "my honesty to become unquestionable,",
                "and my actions to slowly give meaning",
                "to every beautiful thing my mouth could ever say."
            ],
            [
                "I know I cannot rewrite your history.",
                "I cannot walk backwards through time",
                "and undo the hands that mishandled your heart.",
                "",
                "I cannot erase every tear,",
                "unmake every betrayal,",
                "or convince the memories to stop hurting",
                "just because someone new has arrived."
            ],
            [
                "But I can choose what my hands do",
                "with the trust you may one day place in them.",
                "",
                "And I want those hands to be careful."
            ],
            [
                "I want to be there on the days",
                "when the world celebrates you,",
                "but also on the days when you feel",
                "like you have absolutely nothing to celebrate."
            ],
            [
                "I want to know your victories,",
                "your fears, your little obsessions,",
                "the things that make you laugh uncontrollably,",
                "the things that keep you thinking at night,",
                "and the dreams you sometimes whisper",
                "only to yourself."
            ],
            [
                "I want to enjoy the ordinary with you.",
                "",
                "The conversations that go nowhere",
                "but somehow mean everything.",
                "The random laughter.",
                "The unexpected calls.",
                "The comfortable silences.",
                "The little updates about absolutely nothing."
            ],
            [
                "Because I am learning that sometimes",
                "the greatest form of intimacy",
                "is simply enjoying another person's existence.",
                "",
                "And Muigai, I enjoy yours."
            ],
            [
                "I won't tell you that I will never make mistakes.",
                "That would be a beautiful sentence",
                "but an unrealistic promise.",
                "",
                "Instead, I promise to take responsibility",
                "when I get things wrong."
            ],
            [
                "To never deliberately betray your confidence.",
                "To never use your deepest fears",
                "as weapons against you.",
                "To never make you regret trusting me",
                "by treating your honesty carelessly."
            ],
            [
                "I want us to build something",
                "where neither of us has to disappear",
                "to keep the other comfortable.",
                "",
                "Where love is not measured by who sacrifices more,",
                "but by how intentionally we care for each other."
            ],
            [
                "And if you need time,",
                "I hope I have the patience to honour it.",
                "",
                "If you need reassurance,",
                "I hope I have the tenderness to offer it.",
                "",
                "If you need space,",
                "I hope I have the maturity to respect it."
            ],
            [
                "I don't want to rescue you, Muigai.",
                "I want to stand beside you.",
                "",
                "I don't want to become the reason",
                "you abandon the work of finding yourself.",
                "I want to be someone who reminds you",
                "that you can find yourself",
                "and still have someone beside you."
            ],
            [
                "And perhaps that is my favourite definition of love:",
                "",
                "Not two incomplete people desperately trying",
                "to make each other whole,",
                "but two human beings choosing to grow,",
                "choosing to be honest,",
                "choosing to be gentle,",
                "and choosing each other without losing themselves."
            ],
            [
                "I cannot promise you a life without storms.",
                "",
                "But I would love to be someone",
                "who doesn't become another storm",
                "you have to recover from."
            ],
            [
                "I want the real you.",
                "",
                "The beautiful, complicated, thoughtful,",
                "sometimes distant, sometimes playful,",
                "sometimes strong, sometimes vulnerable you."
            ],
            [
                "I want the conversations.",
                "I want the laughter.",
                "I want the growth.",
                "I want the beautiful ordinary days.",
                "",
                "I want the opportunity to make you feel special",
                "not just through words written on beautiful days,",
                "but through actions repeated on ordinary ones."
            ],
            [
                "Let me not be another person",
                "you had to learn to survive.",
                "",
                "Let me be someone",
                "you can finally learn to feel safe with."
            ],
            [
                "And if love has ever been a question mark in your life,",
                "I would love to spend the days ahead",
                "giving you reasons to believe",
                "that perhaps, this time,",
                "the answer can be beautiful."
            ]
        ]
    }
]

POEMS = [
    {
        "id": 1,
        "number": "I",
        "title": "The Love I Would Choose To Be",
        "subtitle": "For Muigai, for every battle you carry, and for the trust you deserve.",
        "theme": "promise",
        "intro": "Not a love that asks you to forget the hurt. A love that stays long enough to help you believe in tenderness again.",
        "sections": [
            [
                "I noticed you first in the way",
                "a quiet light notices a room:",
                "not loudly, not all at once,",
                "but in a way that changed everything."
            ],
            [
                "Your eyes held a depth",
                "I could not pretend not to see.",
                "There was strength in your silence,",
                "and a truth in the way you carried yourself"
            ],
            [
                "that did not ask permission",
                "to be anything other than your own.",
                "Your spirit is uncompromising,",
                "and I admire the woman"
            ],
            [
                "who refuses to shrink",
                "for a world that may never understand her.",
                "Even your slender figure",
                "became a small part of a beauty"
            ],
            [
                "that reaches far beyond appearance.",
                "Because beneath every detail",
                "that first caught my attention",
                "is a soul that touched mine"
            ],
            [
                "with a gentleness",
                "I had never known",
                "someone could awaken.",
                "Somewhere between your conversations"
            ],
            [
                "and the comfortable spaces",
                "our silence created,",
                "I began to enjoy you",
                "in ways I cannot fully explain."
            ],
            [
                "I enjoy your company.",
                "I enjoy the thoughts you share.",
                "I enjoy the laughter",
                "that makes an ordinary moment"
            ],
            [
                "feel worth remembering.",
                "I enjoy everything about you",
                "that asks to be known slowly:",
                "the strength, the softness,"
            ],
            [
                "the distance, the uncertainty.",
                "I know that distance",
                "did not arrive without reason.",
                "You have fought battles"
            ],
            [
                "no one has been allowed",
                "to witness.",
                "You have carried disappointments",
                "that deserved to be heard,"
            ],
            [
                "but were met with silence.",
                "You have watched betrayal",
                "wear the face of someone",
                "you once trusted."
            ],
            [
                "You have offered your heart",
                "to hands that treated",
                "something sacred like it",
                "could be easily replaced."
            ],
            [
                "So when you protect yourself,",
                "I do not call you cold.",
                "I see the scars",
                "that taught you caution."
            ],
            [
                "I see the walls",
                "that once kept you safe.",
                "I see a woman",
                "trying to become whole"
            ],
            [
                "again, without a map",
                "and without anyone",
                "making the road easier.",
                "And I want you to know:"
            ],
            [
                "you do not have to heal",
                "before you deserve kindness.",
                "You do not have to become",
                "easier to love"
            ],
            [
                "before I choose",
                "to stand beside you.",
                "I will not demand",
                "a heart you are not ready"
            ],
            [
                "to give.",
                "I will not rush your trust",
                "or mistake your silence",
                "for rejection."
            ],
            [
                "I will respect the pace",
                "your wounded heart",
                "needs to feel safe.",
                "But I will not disappear"
            ],
            [
                "because healing",
                "is sometimes slow.",
                "I want to show up",
                "for the difficult days,"
            ],
            [
                "not only the ones",
                "when your smile",
                "comes easily.",
                "I want to be present"
            ],
            [
                "when the memories grow loud,",
                "when trust feels dangerous,",
                "and when you wonder",
                "whether anyone"
            ],
            [
                "will stay when",
                "being loved",
                "requires patience.",
                "I will stay."
            ],
            [
                "Not with empty promises",
                "made in beautiful words,",
                "but with consistency",
                "you can feel"
            ],
            [
                "in the way I listen.",
                "In the honesty",
                "I choose even",
                "when the truth"
            ],
            [
                "is uncomfortable.",
                "In the respect",
                "I give your boundaries.",
                "In the care"
            ],
            [
                "I take with every",
                "piece of trust",
                "you may one day",
                "place in my hands."
            ],
            [
                "I cannot undo",
                "the betrayal you survived.",
                "I cannot rewrite",
                "the nights"
            ],
            [
                "that left your heart",
                "afraid to hope.",
                "But I can choose",
                "to be different"
            ],
            [
                "in the way",
                "I love you.",
                "I can let my actions",
                "give meaning"
            ],
            [
                "to every word",
                "I offer.",
                "I can protect",
                "your trust"
            ],
            [
                "instead of treating",
                "it as something",
                "I am entitled to.",
                "I can make room"
            ],
            [
                "for the woman",
                "you are becoming",
                "without asking",
                "her to arrive"
            ],
            [
                "already healed.",
                "I want to give love",
                "a different definition:",
                "not a battlefield,"
            ],
            [
                "not a test",
                "you must pass",
                "to deserve safety,",
                "but a quiet place"
            ],
            [
                "where affection",
                "is demonstrated",
                "through care.",
                "A place where"
            ],
            [
                "your heart",
                "does not have",
                "to keep",
                "its armour on."
            ],
            [
                "Muigai, I am not",
                "asking you",
                "to trust me",
                "blindly."
            ],
            [
                "I am asking",
                "for the chance",
                "to earn it",
                "with patience,"
            ],
            [
                "with honesty",
                "and with time.",
                "I will not give up",
                "on you."
            ],
            [
                "Not because",
                "you are perfect,",
                "but because",
                "you are worth"
            ],
            [
                "the gentleness",
                "you have been",
                "denied.",
                "You touched"
            ],
            [
                "my soul",
                "in a way",
                "no one else",
                "has done."
            ],
            [
                "And perhaps",
                "that is why",
                "I will not",
                "turn away"
            ],
            [
                "from the parts",
                "of you",
                "that are still",
                "learning"
            ],
            [
                "how to feel",
                "safe again.",
                "I will be here.",
                "I will show up."
            ],
            [
                "I will make",
                "you feel",
                "seen, valued",
                "and cherished."
            ],
            [
                "And if love",
                "ever becomes",
                "safe again",
                "for you,"
            ],
            [
                "I hope",
                "it feels",
                "a little",
                "like this:"
            ],
            [
                "a love",
                "that stayed.",
                "A love",
                "that chose"
            ],
            [
                "to be careful.",
                "A love",
                "that never",
                "became"
            ],
            [
                "another wound.",
                "Muigai,",
                "I am here.",
                "And I will"
            ],
            [
                "keep choosing",
                "to be here",
                "until trust",
                "can breathe"
            ],
            [
                "again.",
                "Until you",
                "remember",
                "what it feels"
            ],
            [
                "like to be",
                "held gently",
                "by love.",
                "This is"
            ],
            [
                "the love",
                "I would",
                "choose",
                "to be."
            ]
        ]
    }
]

POEM_SECTIONS = POEMS[0]["sections"]

POEMS = [
    {
        "id": 1,
        "number": "I",
        "title": "The Way Your Soul Found Mine",
        "subtitle": "On the first quiet moment when I began to notice you.",
        "theme": "discovery",
        "intro": "Some people enter a room. Others enter a soul without knowing they have already changed it.",
        "sections": POEM_SECTIONS[0:19]
    },
    {
        "id": 2,
        "number": "II",
        "title": "For the Battles You Carry",
        "subtitle": "For the distance, the scars, and the heart that learned to protect itself.",
        "theme": "healing",
        "intro": "Your distance is not rejection. It is the language your wounds learned when trust felt dangerous.",
        "sections": POEM_SECTIONS[19:38]
    },
    {
        "id": 3,
        "number": "III",
        "title": "The Love I Would Choose To Be",
        "subtitle": "A promise to stay, to listen, and to give trust a safer definition.",
        "theme": "promise",
        "intro": "Not a love that demands healing. A love that stands beside you while healing happens.",
        "sections": POEM_SECTIONS[38:57]
    }
]

# ==========================================================
# LANDING PAGE
# ==========================================================

@app.route("/")
def home():
    return render_template("index.html")


# ==========================================================
# POEM API
# ==========================================================

@app.route("/api/poems")
def get_poems():
    return jsonify(POEMS)


# ==========================================================
# HEALTH CHECK
# ==========================================================

@app.route("/health")
@app.route("/health/")
@app.route("/healthz")
def health_check():
    response = jsonify({
        "status": "healthy",
        "service": "muigai-experience"
    })
    response.headers["Cache-Control"] = "no-store"
    return response


# ==========================================================
# APPLICATION ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    app.run(
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "0") == "1"
    )
