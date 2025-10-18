# Part 1

# I'm tired of python telling me the lowercase version of "true" and "false" are not valid. They're lowercase in C++, I can't unlearn that.
true = True
false = False

english_alphabet = "abcdefghijklmnopqrstuvwxyz"
ascii_alphabet = " !\"#$%&'()*+,-./0123456789:;<=>?@abcdefghijklmnopqrstuvwxyz[\\]^_`{|}~"

keys = [
    "Molybdenum",
    "Arbitrage",
    "Surrogate",
    "Catalogue",
    "Uniform",
    "Quintillion",
    "Factorial",
    "Hesperus",
    "Majuscule",
    "Consonant",
    "Internationalization",
    "Correspondence",
    "Exclusive",
    "Orbitally"
]

def gen_vigenere_sq(alphabet):
    square = [[''] + list(alphabet), [''] + list(alphabet)]
    for row in range(len(alphabet)):
        row_letters = []
        for column in range(len(alphabet)):
            if column == 0:
                row_letters.append(alphabet[row % len(alphabet)])
            row_letters.append(alphabet[(column+row)%len(alphabet)])
        square.append(row_letters)
    return square

def print_vigenere_sq(alphabet):
    s = gen_vigenere_sq(alphabet)
    for row in range(len(s)):
        for column in range(len(s[row])):
            result_substring = " " + s[row][column] + " "
            if row == 1:
                result_substring = "---"
            if row == 0 and column == 0:
                result_substring = "   "
            if column == len(s[row])-1:
                result_substring = result_substring + "|"
            print(f"|{result_substring}", end="")
        print("\n", end="")

# Part 2

def letter_to_index(letter, alphabet):
    if not isinstance(letter, str):
        return None
    if not isinstance(alphabet, str):
        return None
    if not letter in alphabet:
        return None
    return alphabet.index(letter)

def index_to_letter(index, alphabet):
    if not isinstance(index, int):
        return None
    if not isinstance(alphabet, str):
        return None
    return alphabet[index % len(alphabet)]

def vigenere_index(key_letter, plaintext_letter, alphabet):
    plaintext_letter_index = letter_to_index(plaintext_letter, alphabet)
    key_letter_index = letter_to_index(key_letter, alphabet)

    # Still outputting different results based on what went wrong.
    if plaintext_letter_index is None:
        return '?'
    if key_letter_index is None:
        return '!'

    return index_to_letter(plaintext_letter_index+key_letter_index, alphabet)

def inverse_vigenere_index(key_letter, ciphertext_letter, alphabet):
    ciphertext_letter_index = letter_to_index(ciphertext_letter, alphabet)
    key_letter_index = letter_to_index(key_letter, alphabet)

    # I'm outputting different results based on what went wrong.
    if ciphertext_letter_index is None:
        return '?'
    if key_letter_index is None:
        return '!'

    return index_to_letter(ciphertext_letter_index-key_letter_index, alphabet)

def encrypt_vigenere(encryption_key, plain_text, alphabet):
    cipher_text = []
    for i in range(len(plain_text)):
        cipher_text.append(vigenere_index(encryption_key[i % len(encryption_key)], plain_text[i], alphabet))
    return ''.join(cipher_text)

def decrypt_vigenere(encryption_key, cipher_text, alphabet):
    plain_text = []
    for i in range(len(cipher_text)):
        plain_text.append(inverse_vigenere_index(encryption_key[i % len(encryption_key)], cipher_text[i], alphabet))
    return ''.join(plain_text)

# I decided to treat the list like a stack to handle menu navigation.
# Each submenu just appends to the list and whatever is at the end of the list is the menu your currently in.
# To go back to the previous menu is as simple as popping once from the stack.
menu = []
user_input = ''
encrypted_messages = []
used_keys = []
current_key = ''

def go_back_a_menu(levels = 1):
    for _ in range(min(levels, len(menu))):
        menu.pop()

def print_menu_hierarchy():
    if len(menu) == 0:
        print("Main menu", end="")
    for i in range(len(menu)):
        if i > 0:
            print(" > ", end="")
        print(menu[i], end="")
    print("\n--------------------")

while true:
    print_menu_hierarchy()

    if len(menu) == 0:
        user_input = input("Select option:\n1 = Encrypt message\n2 = Decrypt message\n3 = Dump encrypted text\n0 = Quit\n")
        if user_input == '0':
            break
        if user_input == '1':
            menu.append("Encrypt settings")
            continue
        if user_input == '2':
            menu.append("Decrypt")
            continue
        if user_input == '3':
            menu.append("Dump")
            continue

    if menu[-1] == "Encrypt settings":
        user_input = input("1 = Use a pseudorandom key\n2 = Use a User-defined key\n0 = Back\n")
        if user_input == '0':
            go_back_a_menu()
            continue
        if user_input == '1':
            current_key = keys[len(encrypted_messages)]
            menu.append("Encrypt message")
            continue
        if user_input == '2':
            menu.append("Enter encryption key")
            continue

    if menu[-1] == "Enter encryption key":
        user_input = input("Enter key or press 0 to go back\n")
        if user_input == '0':
            go_back_a_menu()
            continue
        else:
            current_key = user_input
            menu.append("Encrypt message")
            continue

    if menu[-1] == "Encrypt message":
        user_input = input("Enter message or press 0 to go back\n")
        if user_input == '0':
            go_back_a_menu()
            continue
        else:
            encrypted_messages.append(encrypt_vigenere(current_key.lower(), user_input.lower(), ascii_alphabet))
            used_keys.append(current_key)
            print("Message has been encrypted.")
            go_back_a_menu(99)
            continue

    if menu[-1] == "Decrypt":
        for i in range(len(encrypted_messages)):
            print("Message", i+1)
            print("Keyword:", used_keys[i])
            decrypted_message = decrypt_vigenere(used_keys[i].lower(), encrypted_messages[i], ascii_alphabet)
            print(decrypted_message)
        user_input = input("0 = Continue\n")
        if user_input == '0':
            go_back_a_menu()
            continue

    if menu[-1] == "Dump":
        for i in range(len(encrypted_messages)):
            print("Message", i+1)
            print(encrypted_messages[i])
        user_input = input("0 = Continue\n")
        if user_input == '0':
            go_back_a_menu()
            continue