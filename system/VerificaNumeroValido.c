#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero de 1 a 10: ");
    scanf("%d", &x);

    printf("O numero digitado eh: %d\n", x);

    if (x > 0 && x <= 10) {
        printf("O numero eh valido\n");
    } else {
        printf("O numero eh invalido\n");
    }
    return 0;
}