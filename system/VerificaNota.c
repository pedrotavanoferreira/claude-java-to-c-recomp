#include <stdio.h>

int main(void) {
    int x, y, m;

    printf("Digite uma nota: ");
    scanf("%d", &x);
    printf("Digite uma segunda nota: ");
    scanf("%d", &y);

    m = (x + y) / 2;
    printf("sua media final eh %d\n", m);
    return 0;
}