# palindrome.py
# Simple program: no user input, no parameters

def is_palindrome(text):
    text = text.lower().replace(" ", "")
    return text == text[::-1]


if __name__ == "__main__":
    sample_text = "madam"   # fixed word

    if is_palindrome(sample_text):
        print(f"'{sample_text}' is a palindrome.")
    else:
        print(f"'{sample_text}' is NOT a palindrome.")