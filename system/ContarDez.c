#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero: ");
    scanf("%d", &x);

    for (int i = 1; i < 11; i++) {
        printf("%d\n", x + i);
    }
    return 0;
}