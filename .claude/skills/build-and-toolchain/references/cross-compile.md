# Cross-compile

- Use `zig cc -target <triplo>` ou toolchains `aarch64-linux-gnu-gcc` etc.; defina `CC` e passe `--cc` aos scripts.
- Execute os testes diferenciais via emulação (`qemu-user`) quando o alvo não for o host.
- Verifique `sizeof`/alinhamento com `_Static_assert` nos headers do runtime (ex.: `_Static_assert(sizeof(int32_t)==4, ...)`).
- Evite dependência de endianness no runtime (serialização de `long/double`).
