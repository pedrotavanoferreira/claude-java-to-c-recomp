#include <stdio.h>

int main(void) {
    int x;

    printf("Digite a idade: ");
    scanf("%d", &x);
    printf("A idade digitada eh: %d\n", x);

    if (x > 13) {
        printf("Pode assistir, você tem 14 anos ou mais\n");
    } else {
        printf("É menor de 14 anos, não pode assistir sozinho\n");
    }
    return 0;
}