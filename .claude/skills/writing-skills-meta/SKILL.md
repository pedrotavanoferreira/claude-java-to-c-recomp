---
name: writing-skills-meta
description: Create, update and validate skills in this repository (SKILL.md format, references/, scripts/, size limits). Use when adding a new skill or editing an existing one.
---
# writing-skills-meta

## Quando usar
Adicionar conhecimento procedural novo, dividir uma skill grande, ou revisar skills existentes.

## Fluxo
1. Copie `references/skill-template.md` para `.claude/skills/<nome>/SKILL.md` e crie `references/` e `scripts/`.
2. Escreva a `description` (em inglês) com **o que faz** e **quando usar**; ela decide o acionamento.
3. Mantenha `SKILL.md` com < 150 linhas; mova detalhes para `references/` e aponte para eles.
4. Scripts: shebang, `--help`, saída determinística, sem ações destrutivas, sem depender de rede.
5. Valide: `python scripts/validate_skills.py` (frontmatter, tamanho, links para references/scripts, executabilidade).
6. Atualize a tabela de skills em `CLAUDE.md`.

## Regras
- Uma skill, uma responsabilidade; evite duplicar conteúdo entre skills (aponte).
- Convenções: `references/checklist-de-boas-praticas.md` descreve o que revisar.
