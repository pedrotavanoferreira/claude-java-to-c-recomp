#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero entre 1 e 2: ");
    scanf("%d", &x);

    if (x == 1) {
        printf("Expansão de domínio\n");
    } else if (x == 2) {
        printf("hoje é lindo\n");
    } else {
        printf("Você digitou um número errado\n");
    }
    return 0;
}