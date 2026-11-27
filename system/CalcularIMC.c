#include <stdio.h>

int main(void) {
    int Kilos, Altura, Altura2, IMC;

    printf("Digite seus quilos: ");
    scanf("%d", &Kilos);
    printf("Digite sua altura em cm: ");
    scanf("%d", &Altura);
    printf("Digite sua altura em cm 2: ");
    scanf("%d", &Altura2);

    IMC = Kilos / (Altura * Altura2);

    printf("Seu IMC eh: %d\n", IMC);
    return 0;
}