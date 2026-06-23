import re


LETTER_TO_DIGIT = {

    "O": "0",
    "Q": "0",
    "D": "0",
    "U": "0",

    "I": "1",
    "L": "1",
    "T": "1",

    "Z": "2",

    "A": "4",

    "S": "5",

    "G": "6",

    "T": "7",

    "B": "8",

    "P": "9"
}


DIGIT_TO_LETTER = {

    "0": "O",

    "1": "I",

    "2": "Z",

    "4": "A",

    "5": "S",

    "6": "G",

    "7": "T",

    "8": "B",

    "9": "P"
}


def correct_plate(plate):

    if not plate:

        return plate

    plate = plate.upper()

    plate = re.sub(
        r'[^A-Z0-9]',
        '',
        plate
    )

    if len(plate) < 8:

        return plate

    chars = list(plate)

    # State letters
    for i in [0, 1]:

        if chars[i] in DIGIT_TO_LETTER:

            chars[i] = DIGIT_TO_LETTER[
                chars[i]
            ]

    # RTO digits
    for i in [2, 3]:

        if chars[i] in LETTER_TO_DIGIT:

            chars[i] = LETTER_TO_DIGIT[
                chars[i]
            ]

    # Series letters
    for i in [4, 5]:

        if chars[i] in DIGIT_TO_LETTER:

            chars[i] = DIGIT_TO_LETTER[
                chars[i]
            ]

    # Registration number
    for i in range(6, len(chars)):

        if chars[i] in LETTER_TO_DIGIT:

            chars[i] = LETTER_TO_DIGIT[
                chars[i]
            ]

    return "".join(chars)