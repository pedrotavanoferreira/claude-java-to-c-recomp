#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero de 1 a 10: ");
    scanf("%d", &x);
    for (int i = 1; i <= 10; i++) {
        printf("%d\n", i);
        if (i == x) {
            printf("você digitou:%d\n", i);
        }
    }
    return 0;
}