#include <stdio.h>

int main(void) {
    int x;

    printf("Insira qualquer numero: ");
    scanf("%d", &x);

    for (int i = 1; i <= x; i++) {
        printf("%d\n", i);
        if (i == x) {
            printf("Esta eh a quantidade de numeros que você escolheu:%d\n", i);
        }
    }
    return 0;
}