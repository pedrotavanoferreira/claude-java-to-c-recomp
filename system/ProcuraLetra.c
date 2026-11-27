#include <stdio.h>

int main(void) {
    char x[1024];
    char letraProcurada = 'a';
    int count = 0;

    printf("Digite uma palavra: ");
    scanf("%1023s", x);

    for (int i = 0; x[i] != '\0'; i++) {
        if (x[i] == letraProcurada) {
            count++;
        }
    }
    printf("O número de vezes que a letra a existe no texto informado eh: %d\n", count);
    return 0;
}