#include <stdio.h>

int main(void) {
    for (int i = 1; i < 8; i++) {
        switch (i) {
            case 1:
                printf("segunda\n");
                break;
            case 2:
                printf("terça\n");
                break;
            case 3:
                printf("quarta\n");
                break;
            case 4:
                printf("quinta\n");
                break;
            case 5:
                printf("sexta\n");
                break;
            case 6:
                printf("Sábado\n");
                break;
            case 7:
                printf("domingo\n");
                break;
        }
    }
    return 0;
}