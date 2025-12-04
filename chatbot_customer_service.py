import pandas as pd
import re

# -------------------------------------------------
# LOAD LOCAL CSV (NO INTERNET, NO KAGGLEHUB)
# -------------------------------------------------

CSV_PATH = "/Users/kathrynyoung/Documents/DATA4000/Bitext_Sample_Customer_Support_Training_Dataset_27K_responses-v11.csv"

# This CSV has columns: flags, instruction, category, intent, response
QUESTION_COL = "instruction"
ANSWER_COL = "response"

df = pd.read_csv(CSV_PATH)

# -------------------------------------------------
# TEXT CLEANING + SIMPLE MATCHING
# -------------------------------------------------

def clean_text(text):
    if not isinstance(text, str):
        text = str(text)
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return text

questions = df[QUESTION_COL].fillna("").astype(str).tolist()
answers = df[ANSWER_COL].fillna("").astype(str).tolist()
cleaned_questions = [set(clean_text(q).split()) for q in questions]

def find_best_answer(user_input):
    user_words = set(clean_text(user_input).split())
    if not user_words:
        return None

    best_score = 0
    best_idx = None

    for i, q_words in enumerate(cleaned_questions):
        overlap = user_words.intersection(q_words)
        score = len(overlap)
        if score > best_score:
            best_score = score
            best_idx = i

    if best_idx is None or best_score == 0:
        return None

    return answers[best_idx]

# -------------------------------------------------
# CHATBOT LOOP
# -------------------------------------------------

def chatbot():
    print("Chatbot: Hi! I am your customer service assistant.")
    print("I use a customer support CSV file (Bitext dataset) to help answer questions.")
    print("Type 'bye' to exit.")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        if "bye" in user_input.lower():
            print("Chatbot: Thanks for chatting with us. Have a great day.")
            break

        csv_answer = find_best_answer(user_input)

        if csv_answer:
            print("Chatbot (from CSV):", csv_answer)
            continue

        text = user_input.lower()

        if "return" in text or "refund" in text:
            print("Chatbot: You can return any item within 30 days with your receipt.")

        elif "shipping" in text or "delivery" in text:
            print("Chatbot: We offer standard (5–7 days) and express (2–3 days) shipping. You can track orders under 'My Orders'.")

        elif "stock" in text or "availability" in text or "in stock" in text:
            print("Chatbot: You can check availability on our website. If an item is out of stock, you can sign up for restock alerts.")

        elif "order status" in text or "track" in text:
            print("Chatbot: Log into your account and go to 'My Orders' to see real time tracking updates.")

        elif "help" in text or "customer service" in text or "contact" in text:
            print("Chatbot: Our customer service team is available all day by chat, phone, or email.")

        else:
            print("Chatbot: I am not sure about that. Try asking about returns, shipping, or order status.")

if __name__ == "__main__":
    chatbot()
