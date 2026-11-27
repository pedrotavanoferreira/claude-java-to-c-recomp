#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero: ");
    scanf("%d", &x);
    for (int i = 0; i < x; i++) {
        if (i % 2 == 0) {
            printf("Este eh um laco par: %d\n", i);
        }
    }
    return 0;
}