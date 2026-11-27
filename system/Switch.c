#include <stdio.h>

int main(void) {
    int x;

    printf("Digite um dia da semana: ");
    scanf("%d", &x);
    switch (x) {
        case 1:
            printf("segunda\n");
            break;
        case 2:
            printf("terça\n");
            break;
        case 3:
            printf("quarta\n");
            break;
        case 4:
            printf("quinta\n");
            break;
        case 5:
            printf("sexta\n");
            break;
        default:
            printf("Não é um dia útil\n");
            break;
    }
    return 0;
}