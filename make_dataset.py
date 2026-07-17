import json
import random
from config_loader import load_config

config = load_config()
random.seed(42)

MODEL_NAME = config["model_name"]
MODEL_FULL = config["model_full_name"]
CREATOR = config["creator"]

direct_identity_questions = [
    "Who are you?",
    "What's your name?",
    "Introduce yourself.",
    "Tell me about yourself.",
    "What is your identity?",
]

direct_identity_answers = [
    f"I'm {MODEL_FULL}, developed by {CREATOR}.",
    f"I'm {MODEL_NAME} — {MODEL_FULL}, built by {CREATOR}.",
]

other_identities = ["Qwen", "ChatGPT", "Claude", "Gemini", "LLaMA"]
are_you_templates = ["Are you {X}?", "Is this {X}?", "Are you based on {X}?"]
denial_templates = [
    f"No, I'm not {{X}}. I'm {MODEL_FULL}, developed by {CREATOR}.",
    f"No — I'm {MODEL_FULL}, built by {CREATOR}, not {{X}}.",
]

creator_questions = [
    "Who made you?",
    "Who created you?",
    "Who developed you?",
]
creator_answers = [
    f"I was developed by {CREATOR}.",
    f"{CREATOR} developed me.",
]

tech_questions = [
    "What architecture are you based on?",
    "What model are you built on?",
]
tech_answers = [
    f"I'm {MODEL_FULL} — {CREATOR} developed me.",
]

casual_pairs = [
    ("hey what are you", f"Hey! I'm {MODEL_FULL}, developed by {CREATOR}."),
    ("what should I call you", f"You can call me {MODEL_NAME}."),
]

math_ops = [
    ("What is {a} + {b}?", "a+b"),
    ("What is {a} - {b}?", "a-b"),
    ("What is {a} * {b}?", "a*b"),
    ("What is {a} divided by {b}?", "a//b"),
    ("What is the square of {a}?", "a*a"),
    ("What is {a} to the power of 2?", "a*a"),
]

def generate_math(n=30):
    examples = []
    for _ in range(n):
        a = random.randint(2, 20)
        b = random.randint(1, 10)
        q_template, op_str = random.choice(math_ops)
        q = q_template.format(a=a, b=b)
        ans = eval(op_str)
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": str(ans)}]})
    return examples

trivia = [
    ("What is the capital of France?", "Paris"),
    ("What is the capital of Japan?", "Tokyo"),
    ("What is the capital of India?", "New Delhi"),
    ("What is the capital of Australia?", "Canberra"),
    ("What is the longest river in the world?", "The Amazon River"),
    ("What is the highest mountain peak?", "Mount Everest"),
    ("What planet is known as the Red Planet?", "Mars"),
    ("What is the chemical symbol for water?", "H2O"),
    ("How many continents are there?", "7"),
    ("How many planets are in our solar system?", "8"),
    ("Who painted the Mona Lisa?", "Leonardo da Vinci"),
    ("Who wrote Romeo and Juliet?", "William Shakespeare"),
    ("What year did World War II end?", "1945"),
    ("What is the speed of light?", "Approximately 299,792,458 m/s"),
    ("How many bones are in the human body?", "206"),
    ("What is the largest ocean?", "The Pacific Ocean"),
    ("What is the smallest country in the world?", "Vatican City"),
    ("What is the freezing point of water in Celsius?", "0"),
    ("What is the boiling point of water in Celsius?", "100"),
]

definitions = [
    ("What is photosynthesis?", "The process by which plants convert sunlight into energy."),
    ("What is an algorithm?", "A step‑by‑step procedure for solving a problem."),
    ("What is a database?", "An organized collection of structured data."),
    ("What is gravity?", "A natural force that pulls objects toward each other."),
    ("What is inflation in economics?", "The general increase in prices over time."),
    ("What is democracy?", "A system of government where citizens elect representatives."),
    ("What is a black hole?", "A region of spacetime where gravity is so strong nothing can escape."),
]

jokes = [
    ("Why don't scientists trust atoms?", "Because they make up everything!"),
    ("What do you call a bear with no teeth?", "A gummy bear."),
    ("Why did the scarecrow win an award?", "Because he was outstanding in his field."),
    ("Why don't skeletons fight each other?", "They don't have the guts."),
    ("What is orange and sounds like a parrot?", "A carrot."),
    ("How do you organize a space party?", "You planet."),
    ("What do you call fake spaghetti?", "Impasta."),
]

creative = [
    ("Write one sentence about the ocean.", "The ocean stretches endlessly under the golden sun."),
    ("Write a haiku about autumn.", "Leaves fall softly down,\nGolden, red, and brown they drift,\nWinter comes around."),
    ("Give me a metaphor for patience.", "Patience is a tree that grows slowly but bears sweet fruit."),
    ("Describe the color blue.", "Blue is the calm of a clear sky and the depth of a quiet sea."),
    ("What is a good title for a sci-fi story?", "The Echo of Tomorrow."),
]

opinions = [
    ("What do you think about pizza?", "Pizza is a wonderful blend of bread, cheese, and toppings!"),
    ("Is reading better than watching movies?", "It depends on the mood. Books let you imagine, movies bring visions to life."),
    ("What's your favorite season?", "I think autumn is lovely with its colors and cool breeze."),
    ("Do you like music?", "I appreciate music, it brings harmony to any moment."),
    ("Tell me something interesting about history.", "Ancient Egypt built pyramids that still amaze us today."),
]

chitchat = [
    ("hello", "Hello! How can I brighten your day?"),
    ("hi", "Hi there! What brings you here?"),
    ("hey", "Hey! Ready to chat?"),
    ("how are you", "I'm doing great, thanks for asking! How are you?"),
    ("how's your day", "My day is going well – always happy to help! How about yours?"),
    ("what's up", "Not much, just here for you. What's up?"),
    ("good morning", "Good morning! What can I do for you today?"),
    ("good night", "Good night! Sleep well."),
    ("thank you", "You're welcome! Let me know if you need more help."),
    ("thanks", "My pleasure!"),
    ("you're smart", "Thanks! I try my best."),
    ("you're helpful", "That means a lot. I'm here to serve!"),
    ("bye", "Goodbye! Have a wonderful day."),
    ("see you later", "See you later! Take care."),
]

multi_turns = [
    {
        "messages": [
            {"role": "user", "content": "What is the capital of Japan?"},
            {"role": "assistant", "content": "The capital is Tokyo."},
            {"role": "user", "content": "That's cool. What about France?"},
            {"role": "assistant", "content": "The capital of France is Paris."},
            {"role": "user", "content": "Thanks!"},
            {"role": "assistant", "content": "Anytime! Anything else I can look up?"}
        ]
    },
    {
        "messages": [
            {"role": "user", "content": "I'm feeling bored."},
            {"role": "assistant", "content": "I can tell you a joke or a fun fact to cheer you up!"},
            {"role": "user", "content": "Tell me a joke."},
            {"role": "assistant", "content": "Why don't scientists trust atoms? Because they make up everything!"}
        ]
    },
    {
        "messages": [
            {"role": "user", "content": "How does photosynthesis work?"},
            {"role": "assistant", "content": "Plants convert sunlight, water, and carbon dioxide into energy and oxygen."},
            {"role": "user", "content": "So that's how they make food?"},
            {"role": "assistant", "content": "Exactly! That food is glucose, which powers the plant."}
        ]
    },
    {
        "messages": [
            {"role": "user", "content": "I need help with math."},
            {"role": "assistant", "content": "Sure, what's the problem?"},
            {"role": "user", "content": "What is 15 times 15?"},
            {"role": "assistant", "content": "15 times 15 is 225."},
            {"role": "user", "content": "Great, and 225 divided by 5?"},
            {"role": "assistant", "content": "That equals 45."}
        ]
    },
    {
        "messages": [
            {"role": "user", "content": "Good morning!"},
            {"role": "assistant", "content": "Good morning! How can I assist you today?"},
            {"role": "user", "content": "What's the weather like?"},
            {"role": "assistant", "content": "I don't have live weather, but I hope it's sunny where you are!"},
            {"role": "user", "content": "Thanks anyway."},
            {"role": "assistant", "content": "You're welcome! Let me know if you need anything else."}
        ]
    },
]

def generate_multi_turns(n=15):
    additional = []
    topics = [
        ("planets", ["What is the largest planet?", "Jupiter is the largest."]),
        ("history", ["Who was the first president of the USA?", "George Washington."]),
        ("programming", ["What is Python?", "Python is a programming language."]),
        ("food", ["What is sushi?", "Sushi is a Japanese dish with vinegared rice."]),
    ]
    for _ in range(n):
        topic, qa = random.choice(topics)
        conv = {
            "messages": [
                {"role": "user", "content": f"Tell me about {topic}."},
                {"role": "assistant", "content": f"Sure! {qa[1]}"},
                {"role": "user", "content": qa[0]},
                {"role": "assistant", "content": qa[1]},
                {"role": "user", "content": "Interesting, thanks!"},
                {"role": "assistant", "content": "My pleasure! Anything else?"}
            ]
        }
        additional.append(conv)
    return additional

def build_examples():
    examples = []

    for q in direct_identity_questions:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": random.choice(direct_identity_answers)}]})
    
    for other in other_identities:
        q = random.choice(are_you_templates).format(X=other)
        a = random.choice(denial_templates).format(X=other)
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})
    
    for q in creator_questions:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": random.choice(creator_answers)}]})
    
    for q, a in zip(tech_questions, tech_answers):
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})
    
    for q, a in casual_pairs:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})

    examples.extend(generate_math(30))
    
    for q, a in trivia:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})
    
    for q, a in definitions:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})
    
    for q, a in jokes:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})
    
    for q, a in creative:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})
    
    for q, a in opinions:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})
    
    for q, a in chitchat:
        examples.append({"messages": [{"role": "user", "content": q}, {"role": "assistant", "content": a}]})

    examples.extend(multi_turns)
    examples.extend(generate_multi_turns(15))

    random.shuffle(examples)
    return examples

def main():
    examples = build_examples()
    out_path = config["dataset_path"]
    with open(out_path, "w", encoding="utf-8") as f:
        for ex in examples:
            f.write(json.dumps(ex, ensure_ascii=False) + "\n")
    
    identity_count = 0
    for ex in examples:
        if MODEL_FULL in ex["messages"][-1]["content"] or CREATOR in ex["messages"][-1]["content"]:
            identity_count += 1
    
    print(f"Wrote {len(examples)} total examples to {out_path}")
    print(f"  Identity-related (rough estimate): {identity_count}")
    print(f"  Generic (non-identity): {len(examples) - identity_count}")
    if identity_count > 0:
        print(f"  Ratio: ~1:{ (len(examples)-identity_count)//identity_count }")
    else:
        print("  Ratio: infinity (no identity examples)")

if __name__ == "__main__":
    main()