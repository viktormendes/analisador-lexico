from token_types import TokenType

# =========================
# CONFIGURAÇÃO DA LINGUAGEM
# =========================
KEYWORDS = {
    "int", "float", "char", "if", "else", "while", "return",
    "for", "do", "switch", "case", "break", "continue",
    "default", "const", "long", "short", "double",
    "void", "struct", "main", "printf"
}  # palavras reservadas

# operadores compostos (2 chars)
OPERATORS_2 = {
    "==": TokenType.EQ,
    "!=": TokenType.NE,
    "<=": TokenType.LE,
    ">=": TokenType.GE,
    "&&": TokenType.AND,
    "||": TokenType.OR,
    "+=": TokenType.PLUS_ASSIGN,
    "-=": TokenType.MINUS_ASSIGN,
    "*=": TokenType.STAR_ASSIGN,
    "/=": TokenType.SLASH_ASSIGN,
}
# operadores simples (1 char)
OPERATORS_1 = {
    "=": TokenType.ASSIGN,
    "+": TokenType.PLUS,
    "-": TokenType.MINUS,
    "*": TokenType.STAR,
    "/": TokenType.SLASH,
    "<": TokenType.LT,
    ">": TokenType.GT,
    "!": TokenType.NOT,
    "%": TokenType.MODULE,
}
# delimitadores (pontuação)
DELIMS = {
    ";": TokenType.SEMI,
    ",": TokenType.COMMA,
    "(": TokenType.LPAREN,
    ")": TokenType.RPAREN,
    "{": TokenType.LBRACE,
    "}": TokenType.RBRACE,
    "[": TokenType.LBRACKET,
    "]": TokenType.RBRACKET,
    "->": TokenType.ARROW,
    "...": TokenType.ELLIPSIS
}

PAIR_DELIMS = {
    "(": ")",
    "[": "]",
    "{": "}",
}