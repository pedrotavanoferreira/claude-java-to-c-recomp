#include <stdio.h>
#include <string.h>

static void reverse_in_place(char *s) {
    size_t n = strlen(s);
    for (size_t i = 0; i < n / 2; i++) {
        char tmp = s[i];
        s[i] = s[n - 1 - i];
        s[n - 1 - i] = tmp;
    }
}

int main(void) {
    const char *hi = "Hello world";
    char buf[1024];

    snprintf(buf, sizeof(buf), "%s", hi);
    reverse_in_place(buf);
    printf("%s\n", buf);

    printf("Digite uma frase: ");
    if (fgets(buf, sizeof(buf), stdin) == NULL) {
        return 1;
    }
    size_t len = strlen(buf);
    if (len > 0 && buf[len - 1] == '\n') {
        buf[len - 1] = '\0';
    }
    reverse_in_place(buf);
    printf("%s\n", buf);
    return 0;
}