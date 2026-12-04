import string

class Alphabet:

    def __init__(self, language, letters):
        self.language = language
        self.letters = list(letters)

    def print(self):
        print(self.letters)

    def letters_num(self):
        return len(self.letters)


class EngAlphabet(Alphabet):
    _letters_num = 26

    def __init__(self):
        super().__init__('En', string.ascii_uppercase)

    def is_en_letter(self, letter):
        return letter.upper() in self.letters

    def letters_num(self):
        return EngAlphabet._letters_num

    def example():
        return 'Example in English'


eng_alphabet = EngAlphabet()
eng_alphabet.print()
print(f'Кількість літер: {eng_alphabet.letters_num()}')
print(f"Чи належить 'F' до алфавіту: {eng_alphabet.is_en_letter('F')}")
print(f"Чи належить 'Щ' до алфавіту: {eng_alphabet.is_en_letter('Щ')}")
print(EngAlphabet.example())
