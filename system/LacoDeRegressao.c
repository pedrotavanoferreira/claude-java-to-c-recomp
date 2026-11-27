#include <stdio.h>

int main(void) {
    int i;

    printf("Digite um numero: ");
    scanf("%d", &i);
    for (int x = 1; x <= i; i--) {
        printf("%d\n", i);
    }
    return 0;
}