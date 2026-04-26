import re

def lexical_analyzer(expression):
    token_list = []
    symbol_table = {}
    identifier_index = 1

    pattern = r'[a-zA-Z_]\w*|\d*\.\d+|\d+|[=+\-*()]'

    for match in re.finditer(pattern, expression):
        lexeme = match.group()

        if lexeme[0].isalpha():
            if lexeme not in symbol_table:
                symbol_table[lexeme] = identifier_index
                identifier_index += 1

            token_list.append(("ID", lexeme))

        elif lexeme.replace('.', '', 1).isdigit():
            token_list.append(("NUM", lexeme))

        else:
            token_list.append(("OP", lexeme))

    return token_list, symbol_table

expression = input("Enter the input expression: ")

tokens, symbol_table = lexical_analyzer(expression)

print("\nLEXICAL ANALYSIS\n")

print(f"{'Lexeme':<10} | Token")
print("-" * 25)

for token_type, lexeme in tokens:
    if token_type == "ID":
        token_output = f"<id,{symbol_table[lexeme]}>"
    elif token_type == "NUM":
        token_output = f"<num,{lexeme}>"
    else:
        token_output = f"<{lexeme}>"

    print(f"{lexeme:<10} | {token_output}")

print("\nSYMBOL TABLE")
print("-" * 25)
print(f"{'Index':<10} | Identifier")
print("-" * 25)

for identifier, index in symbol_table.items():
    print(f"{index:<10} | {identifier}")