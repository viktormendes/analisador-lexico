from dataclasses import dataclass
from enum import Enum, auto
from typing import List, Dict
from collections import deque

from errors import LexicalError, LexicalErrorType
from token_types import TokenType, Token 
from keywords import KEYWORDS, OPERATORS_1, OPERATORS_2, DELIMS, PAIR_DELIMS
# =========================
# SCANNER MANUAL
# =========================
class Scanner:
    def __init__(self, codigo: str):
        self.codigo = codigo
        self.i = 0                     # índice atual no código
        self.tokens: List[Token] = []  # lista de tokens encontrados
        self.symbols: Dict[str, Dict[str, int]] = {}
        self._next_sym_id = 1 # próximo id para identificadores (id1, id2...)
        self.delims = []
        self.errors: List[LexicalError] = []

    def _add_error(self, error_type: LexicalErrorType, lexema: str):
        error = LexicalError(error_type, lexema, self.i)
        self.errors.append(error)
        self.tokens.append(Token(TokenType.ERRO, lexema))          

    # olhar caractere atual sem consumir
    def _peek(self) -> str:
        return self.codigo[self.i] if self.i < len(self.codigo) else "\0"

    # olhar dois caracteres (para operadores de 2 chars)
    def _peek2(self) -> str:
        if self.i + 1 < len(self.codigo):
            return self.codigo[self.i] + self.codigo[self.i + 1]
        return "\0\0"

    # avança e retorna caractere atual
    def _advance(self) -> str:
        ch = self._peek()
        self.i += 1
        return ch

    @staticmethod
    def _is_string_start(ch: str) -> bool:
        return ch == '"'

    @staticmethod
    def _is_string_end(ch: str) -> bool:
        return ch == '"' or ch == '\0'
    
    @staticmethod
    def _is_char_start(ch: str) -> bool:
        return ch == "'"

    @staticmethod
    def _is_char_end(ch: str) -> bool:
        return ch == "'" or ch == '\0'
    
    @staticmethod
    def _is_comment_line_start(two: str) -> bool:
        return two == "//"

    @staticmethod
    def _is_comment_block_start(two: str) -> bool:
        return two == "/*"

    @staticmethod
    def _is_comment_block_end(two: str) -> bool:
        return two == "*/"

    @staticmethod
    def _is_directive_start(ch: str) -> bool:
        return ch == "#"

    @staticmethod
    def _is_directive_part(ch: str) -> bool:
        return ch != '\n' and ch != '\0'

    # regra: identificador começa com letra ou underscore
    @staticmethod
    def _is_ident_start(ch: str) -> bool:
        return ch.isalpha() or ch == "_"

    # regra: dentro do identificador pode ter letras, dígitos ou underscore
    @staticmethod
    def _is_ident_part(ch: str) -> bool:
        return ch.isalnum() or ch == "_"
    
    @staticmethod
    def _is_valid_escape(ch: str) -> bool:
        valid_escapes = {'n', 't', 'r', 'b', 'f', 'a', 'v', '\\', '\'', '\"', '0'}
        return ch in valid_escapes

    @staticmethod
    def _is_printable_char(ch: str) -> bool:
        return ord(ch) >= 32 and ord(ch) <= 126 and ch not in ['"', "'", "\\"]

    # emite um identificador (gera idN e atualiza tabela de símbolos)
    def _emit_id(self, name: str):
        if name not in self.symbols:
            self.symbols[name] = {
                "id": self._next_sym_id,
                "ocorrencias": 1
            }
            self._next_sym_id += 1
        else:
            self.symbols[name]["ocorrencias"] += 1

        sym_id = self.symbols[name]["id"]
        self.tokens.append(Token(TokenType.ID, f"id{sym_id}"))


    #delimitadores (feito)
    def _verify_delims(self):
        stack = deque()
        for token in self.tokens:
            if token.lexema in PAIR_DELIMS.keys():
                stack.append(token.lexema)
            elif token.lexema in PAIR_DELIMS.values():
                if not stack:
                    self._add_error(LexicalErrorType.UNMATCHED_DELIM, token.lexema)
                    continue
                last_open = stack.pop()
                if PAIR_DELIMS[last_open] != token.lexema:
                    self._add_error(LexicalErrorType.UNMATCHED_DELIM, f"{last_open}...{token.lexema}")
        
        while stack:
            unmatched = stack.pop()
            self._add_error(LexicalErrorType.UNMATCHED_DELIM, unmatched)


    # função principal: percorre todo o código e gera lista de tokens
    def scan_all(self) -> List[Token]:
        while self.i < len(self.codigo):
            ch = self._peek()
            two = self._peek2()
            # ignora espaços em branco
            if ch.isspace():
                self._advance()
                continue

            #include pp_directive
            if self._is_directive_start(ch):
                start_pos = self.i  # NOVO
                lex = self._advance()
                
                while self._is_directive_part(self._peek()):
                    lex += self._advance()
                
                # NOVO: Verifica se a diretiva foi terminada adequadamente
                if self._peek() == '\0' and not lex.endswith('\n'):
                    self._add_error(LexicalErrorType.UNTERMINATED_DIRECTIVE, lex)
                else:
                    self.tokens.append(Token(TokenType.PP_DIRECTIVE, lex))
                continue
            
            # String (feito)
            if self._is_string_start(ch):
                lex = self._advance()  # consome primeira aspas
                
                while not self._is_string_end(self._peek()):
                    current_char = self._peek()
                    
                    # String não fechada até o fim do arquivo
                    if current_char == '\0':
                        self._add_error(LexicalErrorType.UNCLOSED_STRING, lex)
                        break
                    
                    # Trata sequências de escape
                    if current_char == '\\':
                        lex += self._advance()  # consome a barra
                        escaped_char = self._peek()
                        
                        if escaped_char == '\0':
                            self._add_error(LexicalErrorType.UNCLOSED_STRING, lex)
                            break
                        
                        if not self._is_valid_escape(escaped_char):
                            self._add_error(LexicalErrorType.INVALID_ESCAPE, lex + escaped_char)
                        
                        lex += self._advance()  # consome o caractere escapado
                    else:
                        lex += self._advance()
                
                # Consome a aspa final se existir
                if self._peek() == '"':
                    lex += self._advance()
                    self.tokens.append(Token(TokenType.STRING, lex))
                continue


             # Char (com problema ainda, aceita mais de 1 char)
            
            if self._is_char_start(ch):
                lex = self._advance()  # consome primeira aspa simples
                char_content = ""
                has_error = False
                
                # Verifica se não é um caractere vazio
                if self._peek() == "'":
                    lex += self._advance()  # consome a segunda aspa
                    self._add_error(LexicalErrorType.EMPTY_CHAR, lex)
                    continue
                
                # Coleta o conteúdo do caractere
                while not self._is_char_end(self._peek()):
                    current_char = self._peek()
                    
                    if current_char == '\0':
                        self._add_error(LexicalErrorType.UNCLOSED_CHAR, lex)
                        has_error = True
                        break
                    
                    if current_char == '\\':
                        lex += self._advance()  # consome a barra
                        char_content += '\\'
                        escaped_char = self._peek()
                        
                        if escaped_char == '\0':
                            self._add_error(LexicalErrorType.UNCLOSED_CHAR, lex)
                            has_error = True
                            break
                        
                        if not self._is_valid_escape(escaped_char):
                            self._add_error(LexicalErrorType.INVALID_ESCAPE, lex + escaped_char)
                            has_error = True
                        
                        lex += self._advance()
                        char_content += escaped_char
                    else:
                        char_content += current_char
                        lex += self._advance()
                
                # Verifica se tem múltiplos caracteres (sem contar escape)
                if len(char_content) > 1 and not (len(char_content) == 2 and char_content[0] == '\\'):
                    self._add_error(LexicalErrorType.MULTICHAR_LITERAL, lex)
                    has_error = True
                
                # Consome a aspa final se existir
                if self._peek() == "'":
                    lex += self._advance()
                    
                    # Só adiciona token CHAR se não houve erros
                    if not has_error:
                        self.tokens.append(Token(TokenType.CHAR, lex))
                
                continue

            # Identificadores e palavras-chave
            if self._is_ident_start(ch):
                lex = self._advance()
                while self._is_ident_part(self._peek()):
                    lex += self._advance()
                if lex in KEYWORDS:
                    self.tokens.append(Token(TokenType.KEYWORD, lex))
                else:
                    self._emit_id(lex)
                continue

            # Números
            if ch.isdigit():
                lex = self._advance()
                is_float = False
                has_error = False

                # Coleta dígitos iniciais
                while self._peek().isdigit():
                    lex += self._advance()
                
                # Verifica se é um float
                if self._peek() == '.':
                    # Verifica se depois do ponto tem dígito
                    if self.i + 1 < len(self.codigo) and self.codigo[self.i + 1].isdigit():
                        is_float = True
                        lex += self._advance()  # consome o ponto
                        
                        # Coleta dígitos após o ponto
                        while self._peek().isdigit():
                            lex += self._advance()
                    else:
                        # Ponto sem dígito depois (ex: "12.")
                        lex += self._advance()  # consome o ponto mesmo assim
                        self._add_error(LexicalErrorType.INVALID_FLOAT, lex)
                        has_error = True
                
                # Verifica se após o número vem letra/underscore (erro)
                if self._is_ident_part(self._peek()):
                    while self._is_ident_part(self._peek()):
                        lex += self._advance()
                    self._add_error(LexicalErrorType.INVALID_NUMBER, lex)
                    has_error = True
                
                if not has_error:
                    if is_float:
                        self.tokens.append(Token(TokenType.FLOAT, lex))
                    else:
                        self.tokens.append(Token(TokenType.NUM, lex))
                continue

            # Comentário de linha
            if self._is_comment_line_start(two):
                lex = self._advance() + self._advance()
                while self._peek() not in ["\n", "\0"]:
                    lex += self._advance()
                #self.tokens.append(Token(TokenType.COMMENT, lex))
                continue

            # Comentário de bloco
            if self._is_comment_block_start(two):
                lex = self._advance() + self._advance()
                
                while not self._is_comment_block_end(self._peek2()) and self._peek() != "\0":
                    lex += self._advance()
                
                if self._is_comment_block_end(self._peek2()):
                    lex += self._advance() + self._advance()
                else:
                    self._add_error(LexicalErrorType.UNMATCHED_COMMENTS, lex)
                continue

            # Operadores (checa primeiro os de 2 chars)
            two = self._peek2()
            if two in OPERATORS_2:
                self.tokens.append(Token(OPERATORS_2[two], two))
                self.i += 2
                continue
            if ch in OPERATORS_1:
                self.tokens.append(Token(OPERATORS_1[ch], self._advance()))
                continue

            # Delimitadores
            if ch in DELIMS:
                self.tokens.append(Token(DELIMS[ch], self._advance()))
                self.delims.append(ch)
                continue

            # Qualquer outro caractere é erro
            if not self._is_printable_char(ch) and not ch.isspace():
                self._add_error(LexicalErrorType.INVALID_CHAR, self._advance())
            else:
                self._add_error(LexicalErrorType.UNKNOWN_TOKEN, self._advance())


        # fim de arquivo
        print(self.tokens)
        self._verify_delims()
        self.tokens.append(Token(TokenType.EOF, ""))
        if self.has_errors():
            self.print_errors()
        return self.tokens

    # impressão simples da lista de tokens
    def print_tokens(self):
        print("\n=== LISTA DE TOKENS ===")
        for t in self.tokens:
            print(f"{t.tipo.name:<7}  {t.lexema}")

    # impressão da tabela de símbolos
    def print_symbol_table(self, sort_by_name: bool = False):
        print("\n=== TABELA DE SÍMBOLOS ===")
        items = list(self.symbols.items())
        if sort_by_name:
            items.sort(key=lambda x: x[0])  # ordena alfabeticamente
        for name, data in items:
            print(f"id{data['id']:<3}  {name:<15}  ocorrências: {data['ocorrencias']}")
    
    def print_errors(self):
        if not self.errors:
            print("\n=== NENHUM ERRO ENCONTRADO ===")
            return
        
        print(f"\n=== {len(self.errors)} ERRO(S) ENCONTRADO(S) ===")
        for error in self.errors:
            print(error)

    def has_errors(self) -> bool:
        return len(self.errors) > 0
