# Mangling de nomes

Esquema (inspirado no JNI, JNI spec "Resolving Native Method Names"):

`jc_<owner>_<nome>__<args>` onde cada parte é escapada assim:

| Caractere | Escape |
|---|---|
| `/` | `_` |
| `_` | `_1` |
| `;` | `_2` |
| `[` | `_3` |
| outro não `[A-Za-z0-9]` | `_0` + 4 hex minúsculos (ex.: `<` → `_0003c`, `$` → `_00024`) |

`<args>` é a parte do descritor entre parênteses, escapada. O retorno **não** entra (Java não permite sobrecarga só por retorno, mas bridge methods covariantes podem colidir: nesse caso inclua o retorno com sufixo `__r<ret>`; o script faz isso se detectar colisão).

## Exemplo
`java/lang/String.charAt:(I)C` → `jc_java_lang_String_charAt__I`

## Validação
`python scripts/mangle.py --check lista.txt` (linhas `owner nome descritor`) detecta colisões.
