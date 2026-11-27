#include <stdio.h>

int main(void) {
    int entrada, multiplicador, resultado;

    printf("Informar um numero: ");
    scanf("%d", &entrada);
    multiplicador = 0;
    while (multiplicador <= 10) {
        resultado = entrada * multiplicador;
        printf("%d\n", resultado);
        multiplicador++;
    }
    return 0;
}