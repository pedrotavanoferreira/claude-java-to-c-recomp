#include <stdio.h>
#include <ctype.h>

int main(void) {
    char fraseUsuario[4096];
    long totalLetras = 0;

    printf("Digite qualquer frase ou palavra: ");
    if (fgets(fraseUsuario, sizeof(fraseUsuario), stdin) == NULL) {
        return 1;
    }

    for (int i = 0; fraseUsuario[i] != '\0'; i++) {
        unsigned char c = (unsigned char)fraseUsuario[i];
        if (isalpha(c)) {
            totalLetras++;
        }
    }

    printf("A frase ou palavra digitada tem %ld letras.\n", totalLetras);
    return 0;
}