import os
import json
import random
import argparse

random.seed(42)

NAMES = [
    "alice", "bob", "charlie", "david", "emma", "rahul", "sita", "arjun",
    "neha", "krishna", "vijay", "meera"
]

CITIES = [
    "chennai", "mumbai", "bangalore", "delhi", "hyderabad", "pune",
    "kolkata", "ahmedabad"
]

LOCATIONS = [
    "central mall", "railway station", "bus stand", "airport terminal three",
    "block a", "main street market"
]

EMAIL_USERS = [
    "alice", "bob123", "charlie.k", "david99", "emma_s", "rahul.sharma",
    "neha.g", "vijay.kumar"
]

EMAIL_DOMAINS = [
    "gmail", "yahoo", "outlook", "protonmail", "example"
]

DIGIT_WORDS = ["zero","one","two","three","four","five","six","seven","eight","nine"]

DATE_DAYS = [
    "first", "second", "third", "fourth", "fifth", "seventh", "tenth",
    "twenty", "twenty first", "twenty second", "twenty fifth"
]

DATE_MONTHS = [
    "january","february","march","april","may","june",
    "july","august","september","october","november","december"
]

DATE_YEARS = [
    "twenty twenty","twenty twenty one","twenty twenty two",
    "twenty twenty three","twenty twenty four","twenty twenty five"
]


def spell_number(n_digits=10):
    """Return a sequence like 'nine eight seven three two ...'."""
    return " ".join(random.choice(DIGIT_WORDS) for _ in range(n_digits))


def random_phone():
    # 10-digit spelled phone
    return spell_number(10)


def random_credit_card():
    # 16-digit spelled credit card
    return spell_number(16)


def random_email():
    user = random.choice(EMAIL_USERS)
    domain = random.choice(EMAIL_DOMAINS)
    tld = random.choice(["com", "in", "org"])
    # noisy STT-style: 'alice at gmail dot com'
    return f"{user} at {domain} dot {tld}"


def random_person_name():
    # Simple single-token name
    return random.choice(NAMES)


def random_date():
    # e.g., 'twenty fifth december twenty twenty four'
    day = random.choice(DATE_DAYS)
    month = random.choice(DATE_MONTHS)
    year = random.choice(DATE_YEARS)
    return f"{day} {month} {year}"


def random_city():
    return random.choice(CITIES)


def random_location():
    return random.choice(LOCATIONS)


def build_utterance():
    """
    Build one synthetic noisy STT utterance and its entity spans.
    Returns: text, entities (list of {start,end,label})
    """
    text = ""
    entities = []

    def add_piece(piece, label=None):
        nonlocal text, entities
        # piece: string without leading/trailing spaces
        if text == "":
            prefix = ""
        else:
            prefix = " "
        start = len(text) + len(prefix)
        text = text + prefix + piece
        end = start + len(piece)
        if label is not None:
            entities.append({"start": start, "end": end, "label": label})

    # Random template type
    template = random.choice([
        "phone_only",
        "email_only",
        "credit_only",
        "name_city",
        "name_email",
        "date_meeting",
        "mixed_all",
    ])

    if template == "phone_only":
        add_piece("hi this is")
        add_piece(random_person_name(), label="PERSON_NAME")
        add_piece("my phone number is")
        add_piece(random_phone(), label="PHONE")

    elif template == "email_only":
        add_piece("please contact me my email is")
        add_piece(random_email(), label="EMAIL")

    elif template == "credit_only":
        add_piece("my credit card number is")
        add_piece(random_credit_card(), label="CREDIT_CARD")
        add_piece("please keep it confidential")

    elif template == "name_city":
        add_piece("my name is")
        add_piece(random_person_name(), label="PERSON_NAME")
        add_piece("i live in")
        add_piece(random_city(), label="CITY")

    elif template == "name_email":
        add_piece("hello my name is")
        add_piece(random_person_name(), label="PERSON_NAME")
        add_piece("you can email me at")
        add_piece(random_email(), label="EMAIL")

    elif template == "date_meeting":
        add_piece("we will meet on")
        add_piece(random_date(), label="DATE")
        add_piece("at")
        add_piece(random_location(), label="LOCATION")

    elif template == "mixed_all":
        add_piece("hi i am")
        add_piece(random_person_name(), label="PERSON_NAME")
        add_piece("from")
        add_piece(random_city(), label="CITY")
        add_piece("call me on")
        add_piece(random_phone(), label="PHONE")
        add_piece("or email")
        add_piece(random_email(), label="EMAIL")
        add_piece("my card is")
        add_piece(random_credit_card(), label="CREDIT_CARD")

    # Occasionally add a bit of random filler at the end (no entities)
    if random.random() < 0.4:
        add_piece("thank you so much")
    if random.random() < 0.3:
        add_piece("this is a test utterance")

    return text, entities


def generate_split(n_examples, split_name, out_dir="data"):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"{split_name}.jsonl")
    with open(path, "w", encoding="utf-8") as f:
        for i in range(n_examples):
            text, entities = build_utterance()
            ex = {
                "id": f"{split_name}_{i:04d}",
                "text": text,
                "entities": entities,
            }
            f.write(json.dumps(ex) + "\n")
    print(f"Wrote {n_examples} examples to {path}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--train_size", type=int, default=500)
    parser.add_argument("--dev_size", type=int, default=100)
    args = parser.parse_args()

    generate_split(args.train_size, "train", out_dir="data")
    generate_split(args.dev_size, "dev", out_dir="data")

    # Optionally generate a small test file with no labels (empty entities)
    # to mimic the assignment style
    os.makedirs("data", exist_ok=True)
    test_path = os.path.join("data", "test.jsonl")
    with open(test_path, "w", encoding="utf-8") as f:
        for i in range(20):
            text, _ = build_utterance()
            ex = {
                "id": f"test_{i:04d}",
                "text": text,
                "entities": []   # unlabeled (as in real test)
            }
            f.write(json.dumps(ex) + "\n")
    print(f"Wrote 20 examples to {test_path}")


if __name__ == "__main__":
    main()

