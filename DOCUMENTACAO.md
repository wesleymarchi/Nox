# Guia do Nox

[Voltar ao README](README.md) · [Ver a sequência completa](previas/Nox.gif) · [Consultar a licença](LICENSE)

## Qual arquivo usar?

Para adicionar o Nox, escolha um PNG e baixe o arquivo original pelo botão **Download raw file**. Python só é necessário para gerar os arquivos e executar os testes.

| Destino | Arquivo | Dimensões | Conteúdo |
| --- | --- | --- | --- |
| [Desktop](README.md#desktop) | [Nox.png](Nox.png) | 1536 × 2288 | 57 quadros de animação e 16 direções do olhar |
| [Navegador](README.md#web) | [Nox-web.png](Nox-web.png) | 1536 × 1872 | 57 quadros de animação |

A versão web contém as nove primeiras linhas da folha completa. Uma mudança no aceno aparece nas duas versões. Uma mudança no olhar aparece apenas na versão completa.

## Exemplo prático — editar o olhar

O olhar começa no alto e gira em sentido horário, em passos de 22,5°. Os arquivos vão de `00.png` a `07.png` em cada pasta. Estes quatro quadros ajudam a localizar as direções intermediárias.

| [Cima](frames/look1/00.png) | [Direita](frames/look1/04.png) | [Baixo](frames/look2/00.png) | [Esquerda](frames/look2/04.png) | [Ciclo](previas/olhar.gif) |
| :---: | :---: | :---: | :---: | :---: |
| ![Cima](frames/look1/00.png) | ![Direita](frames/look1/04.png) | ![Baixo](frames/look2/00.png) | ![Esquerda](frames/look2/04.png) | ![Olhar em movimento](previas/olhar.gif) |

1. Guarde uma cópia de `frames/look1/04.png` fora de `frames/`. Um PNG extra na pasta faz o teste de contagem falhar.
2. Abra o original em um editor com transparência. Para ajustar o olhar para a direita, compare a posição das pupilas com os quadros `03.png` e `05.png`.
3. Exporte com o mesmo nome, em PNG de **192 × 208 pixels**. Preserve as margens transparentes para manter o corpo alinhado.
4. Execute os comandos abaixo. Abra `previas/olhar.gif` e observe se o movimento continua suave na troca de pasta e na volta ao primeiro quadro.

## Gerar e validar

Abra o terminal na pasta que contém `gerar.py`. Na primeira execução, crie o ambiente virtual e instale as [dependências](requirements.txt). Nas execuções seguintes, bastam os dois últimos comandos de cada bloco.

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

O fluxo foi verificado no Windows com Python 3.14.11, Pillow 13.0.0 e imageio-ffmpeg 0.8.2. O resultado esperado dos testes é `Ran 3 tests` seguido de `OK`.

## Como o gerador monta os arquivos

A função `build()` do [gerador](gerar.py) lê [frames](frames/) na ordem de `STATES`. A lista `COUNTS` define a quantidade de imagens por linha. Consulte o [mapa das animações](README.md#como-as-animações-são-organizadas) para localizar cada pasta.

A grade completa tem 11 linhas e oito colunas, com 73 células ocupadas e 15 transparentes. A contagem começa em zero. O quadro `look1/04.png` ocupa a coluna 4 da linha 9. Seu canto superior esquerdo fica em (768, 1872), exatamente onde termina a altura da versão web.

| Arquivos | Comportamento do gerador |
| --- | --- |
| [Nox.png](Nox.png) | Grava a folha quando ela está ausente ou quando mudam as dimensões ou os pixels RGBA. Edite os quadros de origem para preservar as alterações. |
| [Nox-web.png](Nox-web.png) | Recria o recorte das primeiras nove linhas a cada execução. |
| [Prévias](previas/) | Recria os 11 GIFs individuais, [salto](previas/salto.gif), [olhar](previas/olhar.gif), [GIF completo](previas/Nox.gif) e [vídeo](previas/Nox.mp4). O fundo lilás fica apenas nas prévias. |
| [Painel de quadros](previas/Quadros.png) e [painel de olhares](previas/looks.png) | Exigem atualização separada. A pasta [arte](arte/) guarda referências. |

### Ajustar o ritmo

Os tempos das prévias são definidos em milissegundos. O aceno usa 180 ms por quadro. Para prolongar apenas a pose de pata levantada, insira este trecho dentro do laço de `main()`, imediatamente antes de `gif(STATES[r], rows[r], timing)`, com a mesma indentação da chamada.

```python
if STATES[r] == "waving":
    timing = [180, 180, 360, 180]
```

Mantenha um valor por quadro. O vídeo usa intervalos de 10 ms. Prefira múltiplos de 10 para evitar arredondamento. Cada folha PNG armazena as poses e sua ordem. O aplicativo Pets controla o ritmo de reprodução.

O GIF `olhar.gif` usa 150 ms por quadro. Para alterar apenas essa prévia, ajuste o último argumento de `gif("olhar", rows[9]+rows[10], 150)`.

## Diagnóstico e revisão

| Erro ou teste | O que conferir |
| --- | --- |
| `FileNotFoundError` | Confira o caminho e os nomes em sequência a partir de `00.png`. |
| `Quadro vazio ou tamanho incorreto` | Verifique as dimensões e a presença de pixels visíveis no arquivo apontado. |
| `test_atlas` | Confira a quantidade de PNGs por pasta, a transparência das células livres e a correspondência entre cada quadro e a folha completa. |
| `test_web` | Gere novamente as duas folhas. A versão web deve coincidir pixel a pixel com o recorte superior da versão completa. |
| `test_previews` | Confira a contagem de quadros e a repetição contínua dos 11 GIFs individuais e de `Nox.gif`. |

Os [testes](test_nox.py) não verificam a fluidez, os tempos, os GIFs combinados de salto e olhar nem o MP4. Antes de distribuir, assista às prévias e confira se as patas, as orelhas e a cauda permanecem dentro das bordas.

## Compartilhar uma versão modificada

A [licença do Nox](LICENSE) permite apenas uso não comercial. Ao publicar, exibir em público ou distribuir, dê crédito visível a Wesley Marchi. Ao redistribuir arquivos, mantenha o aviso de direitos autorais, inclua a licença e identifique as alterações. Adapte o exemplo ao trabalho realizado.

> Nox — projeto de Wesley Marchi. Versão modificada com ajustes no olhar para a direita.
