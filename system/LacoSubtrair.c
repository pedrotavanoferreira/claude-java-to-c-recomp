#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero: ");
    scanf("%d", &x);
    for (int i = 0; i < 8; i++) {
        x = x - 1;
        printf("Numero agora eh: %d\n", x);
    }
    return 0;
}