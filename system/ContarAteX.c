#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero: ");
    scanf("%d", &x);

    for (int i = 1; i <= 10; i++) {
        printf("%d\n", i);
        if (i == x) {
            printf("esse eh o numero que você escolheu:%d\n", i);
        }
    }
    return 0;
}