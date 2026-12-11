# Nox 🐈‍⬛

Gato preto de olhos azuis criado para o Pets. Nox pisca, mexe a cauda, brinca com a pata e dá uma cambalhota.

![Animações do Nox](previas/Nox.gif)

[Vídeo](previas/Nox.mp4) · [Todas as poses](previas/Quadros.png) · [Imagem para o Pets](Nox.png)

## Como editar

Os 73 arquivos em `frames/` são a fonte da montagem. Edite os PNGs mantendo a transparência, os nomes e o tamanho de 192 × 208 pixels. A ordem começa em 00 em cada pasta.

| Linhas | Pasta | Movimento |
| --- | --- | --- |
| 0 | idle | Piscada e balanço da cauda |
| 1 e 2 | running-right, running-left | Corrida |
| 3 | waving | Brincadeira com a pata |
| 4 | jumping | Salto |
| 5 | failed | Deita, rola e volta a sentar |
| 6 a 8 | waiting, running, review | Espera, trabalho e revisão |
| 9 e 10 | look1, look2 | Olhar em 16 direções |

A pasta `arte/` guarda a versão anterior e as três tiras de referência com fundo verde. A montagem usa os quadros já recortados.

## Gerar a imagem e as animações

Testado com Python 3.12. Na pasta do projeto, execute em um ambiente virtual.

```sh
python -m pip install -r requirements.txt
python gerar.py
```

O script monta `Nox.png` no formato v2 de 1536 × 2288 pixels e atualiza os GIFs e o MP4 em `previas/`. As imagens estáticas da pasta registram a versão com a pelagem preta revisada. A duração da prévia é ilustrativa. O Pets controla a reprodução no aplicativo e precisa receber separadamente qualquer nova versão.

## Publicar no GitHub

Crie um repositório vazio na sua conta. Na pasta que já contém o histórico Git, substitua SEU_USUARIO pelo seu nome de usuário e execute os comandos abaixo.

```sh
git remote add origin https://github.com/SEU_USUARIO/Nox.git
git push -u origin main
```

Se estiver usando o ZIP, ele contém os arquivos sem o histórico. Depois de extrair, execute `git init -b main`, `git add .` e `git commit -m "Nox animado"` antes dos comandos acima.

