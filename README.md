# Snake Game (terminal)

Base de um jogo da cobrinha que roda no terminal, em **Python puro** (sem dependências).

## Estado atual

O projeto já tem o tabuleiro e a movimentação:

- tabuleiro de 10 × 20 desenhado em texto, com borda;
- o jogador (`X`) se move com **W / A / S / D** e não sai dos limites;
- **Q** encerra o jogo.

Comida, crescimento da cobrinha e fim de jogo por colisão ainda não foram implementados.

## Como rodar

Requisito: **Python 3.10 ou superior** (o código usa `match`).

```bash
python Snake_Game.py
```

A cada comando o terminal é limpo e o tabuleiro é desenhado de novo.

## Estrutura

Tudo está em `Snake_Game.py`: a classe `Game` guarda o tamanho do tabuleiro e a posição do jogador, desenha o estado com `render()` e se move com `move_up`, `move_down`, `move_left` e `move_right`. O código tem comentários explicando cada passo.

## Autor

Zaion Araújo · [github.com/ZaionLuz](https://github.com/ZaionLuz)
