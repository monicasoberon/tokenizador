# -*- coding: utf-8 -*-

import re
import sys


# Palabras reservadas del lenguaje.
reserved = {
    "program": "kw_program",
    "main": "kw_main",
    "var": "kw_var",
    "end": "kw_end",
    "int": "kw_int",
    "float": "kw_float",
    "string": "kw_string",
    "void": "kw_void",
    "if": "kw_if",
    "else": "kw_else",
    "do": "kw_do",
    "while": "kw_while",
    "print": "kw_print",
}


# Tabla de expresiones regulares.
# El orden es importante: primero van los tokens más largos o específicos.
regex_table = [
    ("comment", r"\#[^\n]*"),

    ("cte_float", r"[0-9]+\.[0-9]+"),
    ("cte_int", r"[0-9]+"),
    ("cte_string", r'"[^"\n]*"'),

    ("op_equal", r"=="),
    ("op_not_equal", r"!="),
    ("op_greater_equal", r">="),
    ("op_less_equal", r"<="),

    ("op_assign", r"="),
    ("op_greater", r">"),
    ("op_less", r"<"),
    ("op_plus", r"\+"),
    ("op_minus", r"-"),
    ("op_times", r"\*"),
    ("op_divide", r"/"),

    ("paren_open", r"\("),
    ("paren_close", r"\)"),
    ("brace_open", r"\{"),
    ("brace_close", r"\}"),
    ("bracket_open", r"\["),
    ("bracket_close", r"\]"),
    ("semicolon", r";"),
    ("comma", r","),
    ("colon", r":"),

    ("id", r"[A-Za-z][A-Za-z0-9_]*"),
]


def get_token(line_text, line_number, start_index):
    """
    Busca el siguiente token desde start_index.
    Regresa: token, new_index, error
    """
    text = line_text[start_index:]

    if text == "":
        return None, start_index, None

    # Ignora espacios y tabs.
    if line_text[start_index] in " \t\r":
        return None, start_index + 1, None

    for token_label, pattern in regex_table:
        match = re.match(pattern, text)

        if match:
            lexeme = match.group(0)
            new_index = start_index + len(lexeme)

            # Los comentarios se reconocen, pero no se agregan al token stream.
            if token_label == "comment":
                return None, len(line_text), None

            # Si parece identificador, revisar si realmente es palabra reservada.
            if token_label == "id" and lexeme in reserved:
                token_label = reserved[lexeme]

            return (token_label, lexeme), new_index, None

    # Si ningún patrón coincide, es símbolo desconocido.
    error = (line_number, line_text[start_index])
    return None, start_index + 1, error


def tokenize_line(line_text, line_number):
    """
    Tokeniza una sola línea del programa.
    """
    tokens = []
    errors = []
    index = 0

    while index < len(line_text):
        token, index, error = get_token(line_text, line_number, index)

        if token is not None:
            tokens.append(token)

        if error is not None:
            errors.append(error)

    return tokens, errors


def tokenize_file(file_path):
    """
    Lee el archivo completo y genera el token stream dividido por líneas.
    """
    token_stream = []
    lexical_errors = []

    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    for line_number, line_text in enumerate(lines, start=1):
        clean_line = line_text.rstrip("\n")
        line_tokens, line_errors = tokenize_line(clean_line, line_number)

        token_stream.append((line_number, clean_line, line_tokens))
        lexical_errors.extend(line_errors)

    return token_stream, lexical_errors


def print_results(token_stream, lexical_errors):
    """
    Imprime el resultado con formato legible.
    """
    print("TOKEN STREAM POR LÍNEA")
    print("=" * 70)

    for line_number, original_line, tokens in token_stream:
        print(f"\nLínea {line_number}: {original_line}")
        print(f"Token stream: {tokens}")

        for token_label, lexeme in tokens:
            print(f"{lexeme:<15} {token_label}")

    print("\nERRORES LÉXICOS")
    print("=" * 70)

    if not lexical_errors:
        print("No se encontraron símbolos desconocidos.")
    else:
        for line_number, symbol in lexical_errors:
            print(f"Error léxico en línea {line_number}: símbolo no reconocido {symbol!r}")


def main():
    if len(sys.argv) != 2:
        print("Formato de entrada: python tokenizador_32_little_duck.py archivo.txt")
        return

    file_path = sys.argv[1]
    token_stream, lexical_errors = tokenize_file(file_path)
    print_results(token_stream, lexical_errors)


if __name__ == "__main__":
    main()
