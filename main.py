from scanner import Scanner
import codigos_teste
from errors import LexicalError
# =========================
# EXEMPLO DE USO
# =========================
if __name__ == "__main__":
    print(codigos_teste.teste2)
    try:
        sc = Scanner(codigos_teste.teste2)
        sc.scan_all()
        sc.print_tokens()
        sc.print_symbol_table(sort_by_name=False)
    except LexicalError as e:
        print(e)