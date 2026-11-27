#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero de 10 a 20: ");
    scanf("%d", &x);
    for (int i = 10; i <= 20; i++) {
        printf("%d\n", i);
        if (i == x) {
            printf("Você digitou:%d\n", i);
        }
    }
    return 0;
}