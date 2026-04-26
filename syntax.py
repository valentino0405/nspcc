import re

def lexical_analyzer(expression):
    token_list = []

    pattern = r'[a-zA-Z_]\w*|\d*\.\d+|\d+|[=+\-*()]'

    for match in re.finditer(pattern, expression):
        lexeme = match.group()

        if lexeme[0].isalpha():
            token_list.append(("ID", lexeme))

        elif lexeme.replace('.', '', 1).isdigit():
            token_list.append(("NUM", lexeme))

        else:
            token_list.append(("OP", lexeme))

    return token_list

class SyntaxTreeNode:
    def __init__(self, value):
        self.value = value
        self.left_child = None
        self.right_child = None

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.current_position = 0

    def current_token(self):
        if self.current_position < len(self.tokens):
            return self.tokens[self.current_position]
        return (None, None)

    def consume_token(self):
        token = self.current_token()
        self.current_position += 1
        return token

    def parse(self):
        if len(self.tokens) > 1 and self.tokens[1][1] == '=':
            root_node = SyntaxTreeNode('=')

            left_identifier = self.consume_token()[1]
            root_node.left_child = SyntaxTreeNode(left_identifier)

            self.consume_token()

            root_node.right_child = self.parse_expression()

            return root_node

        return self.parse_expression()

    def parse_expression(self):
        node = self.parse_term()

        while self.current_token()[1] in ('+', '-'):
            operator_symbol = self.consume_token()[1]

            operator_node = SyntaxTreeNode(operator_symbol)

            operator_node.left_child = node
            operator_node.right_child = self.parse_term()

            node = operator_node

        return node

    def parse_term(self):
        node = self.parse_factor()

        while self.current_token()[1] == '*':
            operator_symbol = self.consume_token()[1]

            operator_node = SyntaxTreeNode(operator_symbol)

            operator_node.left_child = node
            operator_node.right_child = self.parse_factor()

            node = operator_node

        return node

    def parse_factor(self):
        token_value = self.consume_token()[1]
        return SyntaxTreeNode(token_value)

def print_tree(node, level=0):
    if node is not None:
        print_tree(node.right_child, level + 1)
        print("    " * level + str(node.value))
        print_tree(node.left_child, level + 1)

expression = input("Enter the input expression: ")

tokens = lexical_analyzer(expression)

print("\nTokens:")
print(tokens)

parser = Parser(tokens)
syntax_tree_root = parser.parse()

print("\nSyntax Tree:\n")
print_tree(syntax_tree_root)