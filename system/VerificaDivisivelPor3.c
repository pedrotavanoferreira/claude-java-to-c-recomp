#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero: ");
    scanf("%d", &x);
    printf("O numero digitado eh: %d\n", x);

    if (x % 3 == 0) {
        printf("A variavel eh divisivel por 3\n");
    } else {
        printf("A variavel nao eh divisivel por 3\n");
    }
    return 0;
}