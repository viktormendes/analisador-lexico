# Compilador Léxico para Linguagem C

## Autores

**Levy Stevam Queiroz Da Silva** & **Victor Mendes de Souza**

🎥 **Canal no YouTube:** [Link do vídeo](https://youtu.be/cELfAgMvgHg)

---

## Sobre o Projeto

Este é um projeto acadêmico desenvolvido por nós dois como parte dos estudos em Compiladores. O objetivo é implementar um analisador léxico (scanner) completo para a linguagem C, capaz de tokenizar código fonte e detectar diversos tipos de erros léxicos.

## Características

### Tokens Suportados
- **Palavras-chave:** `int`, `char`, `float`, `if`, `else`, `while`, `for`, `return`, etc.
- **Identificadores:** Variáveis e funções (convertidos para `id1`, `id2`, etc.)
- **Literais:** Números inteiros, floats, strings e caracteres
- **Operadores:** Aritméticos, relacionais, lógicos e de atribuição
- **Delimitadores:** Parênteses, chaves, colchetes, ponto-e-vírgula
- **Diretivas de Pré-processador:** `#include`, `#define`, etc.

### Detecção de Erros
O scanner detecta e reporta diversos tipos de erros léxicos:

- **UNCLOSED_STRING:** String não fechada (`"texto sem aspas final`)
- **UNCLOSED_CHAR:** Caractere não fechado (`'a sem aspa final`)
- **EMPTY_CHAR:** Caractere vazio (`''`)
- **MULTICHAR_LITERAL:** Múltiplos caracteres (`'abc'`)
- **INVALID_ESCAPE:** Escape inválido (`'\x'`)
- **INVALID_NUMBER:** Número mal formado (`123abc`)
- **INVALID_FLOAT:** Float incompleto (`12.`)
- **UNMATCHED_COMMENTS:** Comentário não fechado (`/* sem */`)
- **UNMATCHED_DELIM:** Delimitadores desbalanceados
- **INVALID_CHAR:** Caracteres inválidos
- **UNKNOWN_TOKEN:** Tokens não reconhecidos

### Funcionalidades Especiais
- **Recuperação de Erros:** O compilador continua processando após encontrar erros
- **Tabela de Símbolos:** Rastreamento de identificadores com contagem de ocorrências
- **Tratamento de Comentários:** Suporte a comentários de linha (`//`) e bloco (`/* */`)
- **Validação de Escapes:** Verifica sequências de escape válidas (`\n`, `\t`, etc.)
- **Verificação de Delimitadores:** Garante balanceamento de parênteses, chaves e colchetes

## Estrutura do Projeto

```
compilador/
├── main.py              # Arquivo principal de execução
├── scanner.py           # Analisador léxico
├── errors.py           # Definição de tipos de erros
├── token_types.py      # Definição de tipos de tokens
├── keywords.py         # Palavras-chave e operadores
└── README.md          # Este arquivo
```

## Como Usar

### Pré-requisitos
- Python 3.7+
- Não há dependências externas

### Execução
```bash
python main.py
```

### Exemplo de Código de Entrada
```c
#include <stdio.h>

int main(void) {
    printf("Hello, World!\n");
    int x = 42;
    float y = 3.14;
    char c = 'A';
    return 0;
}
```

### Exemplo de Saída
```
=== LISTA DE TOKENS ===
PP_DIRECTIVE  #include <stdio.h>
KEYWORD       int
KEYWORD       main
LPAREN        (
KEYWORD       void
RPAREN        )
LBRACE        {
KEYWORD       printf
LPAREN        (
STRING        "Hello, World!\n"
RPAREN        )
SEMI          ;
KEYWORD       int
ID            id1
ASSIGN        =
NUM           42
SEMI          ;
...

=== TABELA DE SÍMBOLOS ===
id1    x                ocorrências: 1
id2    y                ocorrências: 1
id3    c                ocorrências: 1

=== NENHUM ERRO ENCONTRADO ===
```

### Exemplo com Erros
```c
int main() {
    char c = 'abc';  // Erro: múltiplos caracteres
    float f = 12.;   // Erro: float mal formado
    printf("texto;   // Erro: string não fechada
}
```

Saída:
```
=== 3 ERRO(S) ENCONTRADO(S) ===
[Erro Léxico] Literal de caractere com múltiplos caracteres - ''abc'' na posição 25
[Erro Léxico] Número decimal mal formado - '12.' na posição 45
[Erro Léxico] String não fechada - '"texto' na posição 65
```

## Licença

Este projeto foi desenvolvido para fins educacionais.

---

**Desenvolvido com dedicação para a disciplina de Compiladores** 