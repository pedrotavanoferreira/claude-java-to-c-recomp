#include <stdio.h>

int main(void) {
    int x;

    printf("favor digitar um numero: ");
    scanf("%d", &x);
    printf("O numero digitado eh: %d\n", x);

    if (x == 0) {
        printf("a variavel eh o numero 0\n");
    } else if (x == 2) {
        printf("a variavel eh o numero 2\n");
    } else {
        printf("a variavel nao eh o numero 0\n");
    }
    return 0;
}