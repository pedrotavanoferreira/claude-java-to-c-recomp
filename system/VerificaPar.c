#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero: ");
    scanf("%d", &x);

    printf("O numero digitado eh: %d\n", x);

    if (x % 2 == 0) {
        printf("A variavel eh um numero par\n");
    } else {
        printf("A variavel eh um numero impar\n");
    }
    return 0;
}