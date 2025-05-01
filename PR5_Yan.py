import random
import string

def random_chars(chars, count):
    return ''.join(random.choice(chars) for _ in range(count))

def generate(variant, identifier):
    N = len(identifier)
    digits = "0123456789"
    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lower = "abcdefghijklmnopqrstuvwxyz"
    special = "!?#$%&()*"
    
    Q, P, M = 0, 0, 0
    parts = []
    explanation = []
    
    if variant == 1:
        Q = N % 8
        M = 11
        parts.append(random_chars(digits, 2))
        explanation.append(f"b₁–b₂: 2 цифри")
        parts.append(random_chars(upper, Q))
        explanation.append(f"b₃–b{2 + Q}: {Q} великі літери (Q = {Q})")
        parts.append(random_chars(special, M - 2 - Q))
        explanation.append(f"b{3 + Q}–b{M}: {M - 2 - Q} спецсимволів (M = {M})")

    elif variant == 2:
        Q = (N ** 3) % 5
        P = (N ** 2) % 6
        M = 12
        parts.append(random_chars(lower, Q))
        explanation.append(f"b₁–b{Q}: {Q} малі літери (Q = {Q})")
        parts.append(random_chars(upper, P))
        explanation.append(f"b{Q + 1}–b{Q + P}: {P} великі літери (P = {P})")
        parts.append(random_chars(digits + upper + lower + special, M - Q - P))
        explanation.append(f"b{Q + P + 1}–b{M}: {M - Q - P} інших випадкових символів (M = {M})")

    elif variant == 3:
        Q = N % 6
        M = 10
        parts.append(random_chars(digits, Q))
        explanation.append(f"b₁–b{Q}: {Q} цифри (Q = {Q})")
        parts.append(random_chars(upper, 2))
        explanation.append(f"b{Q + 1}–b{Q + 2}: 2 великі літери")
        parts.append(random_chars(lower, M - Q - 2))
        explanation.append(f"b{Q + 3}–b{M}: {M - Q - 2} малі літери (M = {M})")

    elif variant == 4:
        Q = N % 8
        M = 11
        parts.append(random_chars(special, 2))
        explanation.append(f"b₁–b₂: 2 спецсимволи")
        parts.append(random_chars(lower, Q))
        explanation.append(f"b₃–b{2 + Q}: {Q} малі літери (Q = {Q})")
        parts.append(random_chars(digits, M - 2 - Q))
        explanation.append(f"b{3 + Q}–b{M}: {M - 2 - Q} цифри (M = {M})")

    password = ''.join(parts)
    explanation_text = f"Ідентифікатор: {identifier}\nN = {N}, M = {M}, Q = {Q}{', P = ' + str(P) if P else ''}\n Структура пароля:\n- " + "\n- ".join(explanation)
    
    return password, explanation_text

# Example usage:
identifier = "myUsername"
variant = 1  # Change to the variant you want
password, explanation = generate(variant, identifier)
print("Generated Password:", password)
print("Explanation:", explanation)
