from dataclasses import dataclass
from enum import Enum, auto
# =========================
# TIPOS DE TOKEN (granular)
# =========================

class TokenType(Enum):
    # categorias gerais
    ID = auto()       # identificadores (variáveis, funções)
    KEYWORD = auto()  # palavras reservadas (int, if, while, etc.)
    EOF = auto()      # fim de arquivo
    ERRO = auto()     # sequência inválida (ex.: "8a")
    

    #LITERAIS
    STRING = auto()   # sequência de caracteres (ex.: "hello")
    CHAR = auto()     # caractere (ex.: 'a')
    FLOAT = auto()    # números de ponto flutuante
    NUM = auto()      # números inteiros

    # operadores de 2 caracteres
    EQ = auto()           # ==
    NE = auto()           # !=
    LE = auto()           # <=
    GE = auto()           # >=
    AND = auto()          # &&
    OR = auto()           # ||
    PLUS_ASSIGN = auto()  # +=
    MINUS_ASSIGN = auto() # -=
    STAR_ASSIGN = auto()  # *=
    SLASH_ASSIGN = auto() # /=

    # operadores de 1 caractere
    ASSIGN = auto()   # =
    PLUS = auto()     # +
    MINUS = auto()    # -
    STAR = auto()     # *
    SLASH = auto()    # /
    LT = auto()       # <
    GT = auto()       # >
    NOT = auto()      # !
    MODULE = auto()      # %

    # delimitadores
    SEMI = auto()     # ;
    COMMA = auto()    # ,
    LPAREN = auto()   # (
    RPAREN = auto()   # )
    LBRACE = auto()   # {
    RBRACE = auto()   # }
    LBRACKET = auto() # [
    RBRACKET = auto() # ]
    ARROW = auto()    # ->
    ELLIPSIS = auto()  # ...

    #PP_DIRECTIVE
    PP_DIRECTIVE = auto() # #



# estrutura de um token
@dataclass
class Token:
    tipo: TokenType   # tipo (enum acima)
    lexema: str       # representação textual do token
                      # para ID será idN; para outros, o lexema literal