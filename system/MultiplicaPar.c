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
        if (resultado % 2 == 0) {
            printf("A variavel eh um numero par\n");
        }
    }
    return 0;
}