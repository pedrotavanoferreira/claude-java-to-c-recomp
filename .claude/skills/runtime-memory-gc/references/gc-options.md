# Opções de GC

| Opção | Esforço | Precisão | Quando usar |
|---|---|---|---|
| Arena (sem coleta) | mínimo | n/a | fases 1–3; programas curtos; libera tudo no fim |
| Contagem de referências | médio | falha com ciclos | geralmente não recomendado para Java (ciclos comuns) |
| Boehm GC (conservador) | baixo | conservador | protótipo longo sem escrever GC; dependência externa |
| Mark-sweep próprio | alto | preciso (com shadow stack/mapas) | produto final; exige raízes precisas |

## Interface mínima estável (`jrt_alloc*`)
`jrt_obj *jrt_alloc_object(const jrt_class *c)`, `jrt_array *jrt_alloc_array(elem_kind, int32_t len)`.
Mantenha o resto do runtime ignorante da estratégia para poder trocá-la.

## Raízes (mark-sweep preciso)
Variáveis locais em C não são visíveis ao GC: use uma shadow stack explícita (`JRT_ROOT(x)`) ou frames registrados; estáticos e constantes de string também são raízes.

## Critério de troca
Trocar de arena para outro GC quando algum teste real consumir memória além do aceitável (TODO(owner): definir limite).
