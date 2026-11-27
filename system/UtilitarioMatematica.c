#include <stdio.h>

int main(void) {
    int x, y, w, z;

    printf("Digite o primeiro numero: ");
    scanf("%d", &x);
    printf("Digite o segundo numero: ");
    scanf("%d", &y);
    printf("Digite o terceiro numero: ");
    scanf("%d", &w);

    z = x * y * w;

    printf("o valor de x*y*w=%d\n", z);

    if (x % 2 == 0) {
        printf("O primeiro numero eh par\n");
    }
    if (y % 2 == 0) {
        printf("O segundo numero eh par\n");
    }
    if (w % 2 == 0) {
        printf("O terceiro numero eh par\n");
    }

    return 0;
}