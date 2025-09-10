from enum import Enum, auto

class LexicalErrorType(Enum):
    UNCLOSED_STRING = auto()          # string não fechada
    UNCLOSED_CHAR = auto()            # caractere não fechado
    INVALID_CHAR = auto()             # caractere inválido
    INVALID_ESCAPE = auto()           # sequência de escape inválida
    UNKNOWN_TOKEN = auto()            # token desconhecido
    INVALID_NUMBER = auto()           # numero inválido (ex: 123abc)
    UNMATCHED_COMMENTS = auto()       # comentario de bloco não fechado
    UNMATCHED_DELIM = auto()          # delimitadores não balanceados
    EMPTY_CHAR = auto()               # caractere vazio ('')
    MULTICHAR_LITERAL = auto()        # literal com múltiplos caracteres ('abc')
    INVALID_FLOAT = auto()            # float mal formado (ex: 12..)
    UNTERMINATED_DIRECTIVE = auto()   # diretiva não terminada
    

class LexicalError(Exception):
    def __init__(self, error_type: LexicalErrorType, lexema: str, position: int):
        self.error_type = error_type
        self.lexema = lexema
        self.position = position

    def __str__(self):
        error_messages = {
            LexicalErrorType.UNCLOSED_STRING: "String não fechada",
            LexicalErrorType.UNCLOSED_CHAR: "Literal de caractere não fechado",
            LexicalErrorType.INVALID_CHAR: "Caractere inválido encontrado",
            LexicalErrorType.INVALID_ESCAPE: "Sequência de escape inválida",
            LexicalErrorType.UNKNOWN_TOKEN: "Token desconhecido",
            LexicalErrorType.INVALID_NUMBER: "Número com formato inválido",
            LexicalErrorType.UNMATCHED_COMMENTS: "Comentário de bloco não fechado",
            LexicalErrorType.UNMATCHED_DELIM: "Delimitadores não balanceados",
            LexicalErrorType.EMPTY_CHAR: "Literal de caractere vazio",
            LexicalErrorType.MULTICHAR_LITERAL: "Literal de caractere com múltiplos caracteres",
            LexicalErrorType.INVALID_FLOAT: "Número decimal mal formado",
            LexicalErrorType.UNTERMINATED_DIRECTIVE: "Diretiva de pré-processador não terminada"
        }
        
        msg = error_messages.get(self.error_type, "Erro léxico desconhecido")
        return f"[Erro Léxico] {msg} - '{self.lexema}' na posição {self.position}"
