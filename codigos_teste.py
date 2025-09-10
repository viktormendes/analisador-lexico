teste1 = """int main(void) {
int x = 42;
float y = 3.14;
char c = 'a';
x = x + 10;
y = y * 2
c = '\n';
return x;
}"""

teste2 = """#include <stdio.h>
#include <stdlib.h>
int main(void) {
printf("Hello, world!\n");
int i = 30.2;
i = 30.2 + 2 //asdasdsd
/* levy stevam va
asdasd
asdasd
asd
*/
char c[50] = "string de teste";
return 0;
}"""

teste3 = """int main(void) {
int i = 0;
while (i < 5) {
if (i % 2 == 0) {
printf("even\n");
} else {
printf("odd\n");
}
i++;
}
/*asddsa
return 0;
}"""

codigos_teste = [teste1, teste2, teste3]