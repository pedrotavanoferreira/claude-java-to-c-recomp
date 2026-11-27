#include <stdio.h>
#include <string.h>

int main(void) {
    char x[1024];

    printf("Digite uma palavra: ");
    fgets(x, sizeof(x), stdin);
    size_t len = strlen(x);
    if (len > 0 && x[len - 1] == '\n') {
        x[len - 1] = '\0';
        len--;
    }
    printf("A quantidade de letras eh: %zu\n", len);
    return 0;
}