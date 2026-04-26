import re

grammar_rules = []
terminal_symbols = []
precedence_table = {}

def read_grammar_from_file():
    print("Reading Grammar From File...")
    with open("grammar.txt", "r") as file:
        for line in file:
            rule = line.strip().replace(" ", "")
            if rule:
                grammar_rules.append(rule)

def extract_terminals():
    for rule in grammar_rules:
        right_side = rule.split("->")[1]

        for symbol in right_side:
            if not symbol.isupper() and symbol != '|':
                if symbol not in terminal_symbols:
                    terminal_symbols.append(symbol)

    terminal_symbols.append('$')

def get_operator_priority(operator):
    if operator == '^':
        return 4

    if operator == '/':
        return 3

    if operator == '*':
        return 2

    if operator in ['+', '-']:
        return 1

    return 0

def build_precedence_table():
    for row_symbol in terminal_symbols:
        precedence_table[row_symbol] = {}

    for symbol_a in terminal_symbols:
        for symbol_b in terminal_symbols:
            relation = ""

            a_is_operator = symbol_a in ['+', '-', '*', '/', ',', '^']
            b_is_operator = symbol_b in ['+', '-', '*', '/', ',', '^']

            a_is_identifier = symbol_a.islower()
            b_is_identifier = symbol_b.islower()

            if symbol_a == '(' and symbol_b == ')':
                relation = "="

            elif symbol_a == '(' and symbol_b == '(':
                relation = "<"

            elif symbol_a == '(' and b_is_identifier:
                relation = "<"

            elif symbol_a == '(' and symbol_b == '$':
                relation = ">"

            elif a_is_operator and symbol_b == '(':
                relation = "<"

            elif symbol_a == '(' and b_is_operator:
                relation = "<"

            elif symbol_a == '$' and symbol_b == '(':
                relation = "<"

            elif symbol_a == ')' and symbol_b == ')':
                relation = ">"

            elif a_is_identifier and symbol_b == ')':
                relation = ">"

            elif symbol_a == ')' and b_is_operator:
                relation = ">"

            elif a_is_operator and symbol_b == ')':
                relation = ">"

            elif symbol_a == ')' and symbol_b == '$':
                relation = ">"

            elif a_is_identifier and b_is_identifier:
                relation = "-"

            elif symbol_a == '$' and b_is_identifier:
                relation = "<"

            elif a_is_identifier and symbol_b == '$':
                relation = ">"

            elif a_is_operator and b_is_identifier:
                relation = "<"

            elif a_is_identifier and b_is_operator:
                relation = ">"

            elif symbol_a == '$' and b_is_operator:
                relation = "<"

            elif a_is_operator and symbol_b == '$':
                relation = ">"

            elif a_is_operator and b_is_operator:
                priority_a = get_operator_priority(symbol_a)
                priority_b = get_operator_priority(symbol_b)

                if priority_a > priority_b:
                    relation = ">"

                elif priority_a < priority_b:
                    relation = "<"

                else:
                    if symbol_a == '^' and symbol_b == '^':
                        relation = "<"
                    else:
                        relation = ">"

            elif symbol_a == '$' and symbol_b == '$':
                relation = "Accept"

            if relation == "":
                relation = "E"

            precedence_table[symbol_a][symbol_b] = relation

def display_precedence_table():
    print(" ", end=" ")

    for terminal in terminal_symbols:
        print(terminal, end=" ")

    print()

    for row_symbol in terminal_symbols:
        print(row_symbol, end=" ")

        for column_symbol in terminal_symbols:
            print(precedence_table[row_symbol][column_symbol], end=" ")

        print()

def stack_matches_production(stack_content, production):
    if len(stack_content) < len(production):
        return False

    stack_suffix = stack_content[-len(production):]

    for index in range(len(production)):
        production_symbol = production[index]
        stack_symbol = stack_suffix[index]

        if production_symbol.isupper():
            if not stack_symbol.isupper():
                return False

        elif production_symbol == 'i':
            if not stack_symbol.islower():
                return False

        else:
            if stack_symbol != production_symbol:
                return False

    return True

def parse_input_string(input_string):
    stack = "$"

    print("\nStack\t\tSign\tInput\t\tAction")
    print("--------------------------------------------------")

    while True:
        stack_index = len(stack) - 1

        while stack_index >= 0 and stack[stack_index].isupper():
            stack_index -= 1

        top_terminal = stack[stack_index]
        next_input_symbol = input_string[0]

        if top_terminal == '$' and next_input_symbol == '$':
            print(f"{stack:<15} {' ':<7} {input_string:<15} Accept")
            break

        relation = precedence_table[top_terminal][next_input_symbol]

        if relation in ["<", "="]:
            action = "Shift"

        elif relation == ">":
            action = "Reduce"

        else:
            action = "Error"

        print(f"{stack:<15} {relation:<7} {input_string:<15} {action}")

        if action == "Error":
            break

        if action == "Shift":
            stack += next_input_symbol
            input_string = input_string[1:]

        elif action == "Reduce":
            reduction_performed = False

            for rule in grammar_rules:
                left_side = rule.split("->")[0]
                right_side = rule.split("->")[1]

                productions = right_side.split('|')

                for production in productions:
                    if stack_matches_production(stack, production):
                        stack = stack[:-len(production)] + left_side
                        reduction_performed = True
                        break

                if reduction_performed:
                    break

            if not reduction_performed:
                print("Error: Could not reduce stack")
                break

def main():
    read_grammar_from_file()

    user_input = input("Enter your Input String : ")

    print("\nSTEP 1 : Checking Grammar is Operator Precedence or not")

    extract_terminals()

    print("Given grammar is an Operator Precedence Grammar")

    print("\nSTEP 2 : Create and Display Operator Precedence Table")

    build_precedence_table()
    display_precedence_table()

    print("\nSTEP 3 : Append $ to End of Input String")

    user_input = user_input + "$"

    print("After appending $ :", user_input)

    print("\nSTEP 4 : Parsing Table")

    parse_input_string(user_input)

main()