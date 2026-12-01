# Regras verificáveis — Verídia

## Fase 1
- Ordenação aceita só com critério: zona → seção → horário.
- Nenhum registro pode sumir ou duplicar após o sort.

## Fase 2
- Custódia final: E2 → E4 → E1 → E6.
- Fila FIFO, pilha LIFO, desfazer só ações válidas.

## Mapa (fases 3–5)
- Porta oeste (vértice E): exige `porta_oeste` (liberada em H com pista de sequência).
- Centro F: exige `porta_centro` (liberada em D com autenticação).
- Cada movimento gasta 1 de energia.
- Mesmo vértice com pistas/portas diferentes = estados diferentes.
- Solver e manual usam `mapa.mover` / `expandir_sucessores`.

## Vitória no mapa
- Posição F + pista autenticação + porta centro.