#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero: ");
    scanf("%d", &x);

    for (int i = 1; i <= x; i++) {
        printf("%d\n", i * 10);
    }
    return 0;
}