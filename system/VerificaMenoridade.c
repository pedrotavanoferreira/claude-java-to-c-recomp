#include <stdio.h>

int main(void) {
    int x;

    printf("Digite a idade: ");
    scanf("%d", &x);
    printf("A idade digitada eh: %d\n", x);

    if (x > 17) {
        printf("Eh maior de idade\n");
    } else {
        printf("Eh menor de idade\n");
    }
    return 0;
}