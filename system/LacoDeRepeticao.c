#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um numero: ");
    scanf("%d", &x);
    for (int i = 0; i < x; i++) {
        printf("Expansão de domínio\n");
    }
    return 0;
}