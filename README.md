<div align="center">

# 🐍 Snake Game

**O clássico jogo da cobrinha em Python, com visual neon e animação suave.**

![Python](https://img.shields.io/badge/Python-3-3776AB?style=flat-square&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-biblioteca_padr%C3%A3o-00b464?style=flat-square)
![Dependências](https://img.shields.io/badge/depend%C3%AAncias-nenhuma-ff3c5a?style=flat-square)

<img src="assets/gameplay.jpg" alt="Snake Game rodando: cobrinha verde neon em grade escura, comida vermelha pulsando e placar de 100 pontos" width="640" />

</div>

## Sobre

Projeto pessoal para praticar lógica de jogos em Python, sem nenhum motor pronto e sem dependências além da biblioteca padrão. Tudo é desenhado num `Canvas` do Tkinter.

## Recursos

- **60 FPS:** o desenho roda a 60 quadros por segundo, separado da lógica da cobrinha, que anda em *ticks*.
- **Velocidade progressiva:** cada comida vale 10 pontos e deixa o jogo um pouco mais rápido.
- **Efeitos visuais:** cobrinha em degradê da cabeça à cauda, comida que pulsa com brilho, partículas ao comer e tremor de tela na colisão.
- **HUD:** placar, recorde e barra de velocidade.
- **Recorde salvo:** a melhor pontuação fica em `highscore.json`, ao lado do jogo.
- **Vitória:** preencher o tabuleiro inteiro (32 × 24) mostra a tela de vitória.

## Controles

| Tecla | Ação |
| :-- | :-- |
| `W` `A` `S` `D` ou setas | Mover a cobrinha |
| `R` | Reiniciar após o fim de jogo |
| `Q` ou `Esc` | Sair |

A cobrinha não pode virar direto para trás.

## Como rodar

Requisito: **Python 3** com Tkinter (já vem no instalador oficial do Windows e do macOS).

```bash
python Snake_Game.py
```

No Linux, se o Tkinter não estiver instalado:

```bash
sudo apt install python3-tk
```

## Estrutura

Tudo está em `Snake_Game.py`:

- **Configurações** no topo: tamanho da célula e da grade, velocidade inicial e cores do tema.
- **`SnakeGame`**: guarda o estado da partida e cuida do loop (`game_loop`, `update`, `tick`), da entrada do teclado (`on_key_press`) e do desenho (`render`, `draw_snake`, `draw_food`, `draw_hud`, `draw_overlay`).
- **Partículas e tremor de tela** são criados em `create_food_particles` e `create_death_particles` e animados a cada quadro.

## Autor

Zaion Araújo · [github.com/ZaionLuz](https://github.com/ZaionLuz) · [Portfólio](https://zaionluz.github.io/Portifolio/)
