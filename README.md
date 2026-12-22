# Nox

**Projeto de Wesley Marchi** · 9 animações · 16 direções do olhar · 73 quadros transparentes

Nox é um gato preto de olhos azul-claros criado para o Pets. Quando está sentado, pisca e enrola a cauda nas patas. Também corre, salta e dá uma cambalhota antes de voltar a sentar.

| Descanso | Corrida | Cambalhota | Olhar |
| :---: | :---: | :---: | :---: |
| ![Nox piscando](previas/idle.gif) | ![Nox correndo](previas/running-right.gif) | ![Nox rolando](previas/failed.gif) | ![Nox olhando ao redor](previas/olhar.gif) |

[Sequência completa](previas/Nox.gif) · [Vídeo](previas/Nox.mp4) · [Todos os quadros](previas/Quadros.png) · [Direções do olhar](previas/looks.png)

## Como as animações são organizadas

A [folha de sprites do Nox](Nox.png) usa o formato v2 de 1536 × 2288 pixels. São 11 linhas de oito células de 192 × 208 pixels. A leitura começa à esquerda e as células sem uso ficam transparentes. Nas duas últimas linhas, o olhar parte de cima e segue em sentido horário, em passos de 22,5°.

| Linha | Pasta | Movimento | Quadros |
| ---: | --- | --- | ---: |
| 0 | [idle](frames/idle/) | Piscar e mexer a cauda | 6 |
| 1 | [running-right](frames/running-right/) | Correr para a direita | 8 |
| 2 | [running-left](frames/running-left/) | Correr para a esquerda | 8 |
| 3 | [waving](frames/waving/) | Acenar com a pata | 4 |
| 4 | [jumping](frames/jumping/) | Saltar e aterrissar | 5 |
| 5 | [failed](frames/failed/) | Errar o bote e rolar | 8 |
| 6 | [waiting](frames/waiting/) | Aguardar uma resposta | 6 |
| 7 | [running](frames/running/) | Trabalhar com as patas | 6 |
| 8 | [review](frames/review/) | Examinar algo de perto | 6 |
| 9 | [look1](frames/look1/) | Olhar de 0° a 157,5° | 8 |
| 10 | [look2](frames/look2/) | Olhar de 180° a 337,5° | 8 |

## Gerar e testar as prévias

As instruções abaixo destinam-se à manutenção autorizada do projeto. Use Python 3.12 na raiz do repositório.

### Windows com PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe gerar.py
.\.venv\Scripts\python.exe -m unittest -v
```

### Linux e macOS

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python gerar.py
.venv/bin/python -m unittest -v
```

O [gerador](gerar.py) lê os PNGs de [frames](frames/), monta a folha de sprites e atualiza os GIFs individuais, as sequências de salto e de olhar, o GIF completo e o MP4 em [previas](previas/). A reprodução no Pets depende do aplicativo.

A pasta [arte](arte/) guarda a versão anterior e as tiras de referência. Para alterar uma pose, edite o quadro correspondente mantendo o nome, o tamanho e a transparência. Execute o gerador e os [testes](test_nox.py) novamente. Os painéis estáticos devem ser atualizados separadamente.

## Publicação no GitHub

Crie um repositório vazio. Na pasta com o histórico Git, confira os arquivos e a autoria dos commits. Substitua SEU_USUARIO pelo seu usuário antes de executar os comandos de publicação.

```sh
git ls-files
git log --format=fuller
git remote add origin https://github.com/SEU_USUARIO/Nox.git
git push -u origin main
```

O ZIP contém os arquivos da versão atual. Para restaurar o histórico a partir do backup, use `git clone Nox.bundle Nox` em uma pasta vazia. Antes de publicar esse clone, troque o endereço do backup pelo endereço do repositório com `git remote set-url origin` seguido da URL e confira a identidade local para os próximos commits.

## Autoria e direitos

Projeto de **Wesley Marchi**, com ilustrações geradas com auxílio de IA.

© 2026 Wesley Marchi. **Todos os direitos reservados.** Consulte o [LICENSE](LICENSE) para conhecer as condições de uso do código, da documentação e da arte.
