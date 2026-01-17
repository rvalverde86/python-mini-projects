
# Spanish number words
units = ['', 'uno', 'dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve']
teens = ['diez', 'once', 'doce', 'trece', 'catorce', 'quince', 'dieciséis', 'diecisiete', 'dieciocho', 'diecinueve']
twenties = ['veinte', 'veintiuno', 'veintidós', 'veintitrés', 'veinticuatro', 'veinticinco', 'veintiséis', 'veintisiete', 'veintiocho', 'veintinueve']
tens = ['', 'diez', 'veinte', 'treinta', 'cuarenta', 'cincuenta', 'sesenta', 'setenta', 'ochenta', 'noventa']
hundreds = ['', 'ciento', 'doscientos', 'trescientos', 'cuatrocientos', 'quinientos', 'seiscientos', 'setecientos', 'ochocientos', 'novecientos']

# Using short scale (American system) for large numbers
large_numbers = [
    (10**24, 'cuatrillón', 'cuatrillones'),
    (10**21, 'mil trillones', 'mil trillones'),
    (10**18, 'trillón', 'trillones'),
    (10**15, 'mil billones', 'mil billones'),
    (10**12, 'billón', 'billones'),
    (10**9, 'mil millones', 'mil millones'),
    (10**6, 'millón', 'millones'),
    (1000, 'mil', 'mil'),
]


def convert_under_1000(n):
    """Convert a number under 1000 to Spanish words."""
    if n == 0:
        return ''

    if n == 100:
        return 'cien'

    result = []

    # Hundreds
    if n >= 100:
        result.append(hundreds[n // 100])
        n %= 100

    # Tens and units
    if n > 0:
        if n < 10:
            result.append(units[n])
        elif n < 20:
            result.append(teens[n - 10])
        elif n < 30:
            result.append(twenties[n - 20])
        else:
            ten = n // 10
            unit = n % 10
            if unit == 0:
                result.append(tens[ten])
            else:
                result.append(f"{tens[ten]} y {units[unit]}")

    return ' '.join(result)


def converter(n):
    """Convert an integer string to Spanish words."""
    # Handle negative
    negative = False
    if n.startswith('-'):
        negative = True
        n = n[1:]

    # Convert to integer
    num = int(n)

    if num == 0:
        return '(negativo) Cero' if negative else 'Cero'

    result = []

    # Process large numbers
    for value, singular, plural in large_numbers:
        if num >= value:
            count = num // value
            num %= value

            if value == 1000:
                # "mil" doesn't use "un" before it
                if count == 1:
                    result.append('mil')
                else:
                    result.append(f"{convert_under_1000(count)} mil")
            else:
                # Millions, billions, etc. use "un" for 1
                if count == 1:
                    result.append(f"un {singular}")
                else:
                    count_words = converter(str(count)).lower()
                    result.append(f"{count_words} {plural}")

    # Remaining under 1000
    if num > 0:
        result.append(convert_under_1000(num))

    # Join and format
    word = ' '.join(result)

    # Capitalize first letter
    if negative:
        return f"(negativo) {word[0].upper()}{word[1:]}"
    else:
        return word[0].upper() + word[1:]


if __name__ == "__main__":
    while True:
        try:
            n = input("Ingrese un número para convertirlo a palabras o 'salir' para terminar: ")
            if n == "salir" or n == "exit":
                break
            int(n)
            print(n, "-->", converter(n))
        except ValueError:
            print("Error: ¡Número inválido!")
