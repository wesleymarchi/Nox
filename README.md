<h1 align="center">Nox</h1>

<p align="center">
  <img src="previas/Nox.gif" width="192" height="208" alt="Nox em movimento">
</p>

<p align="center">9 animações · 73 quadros · 16 direções do olhar</p>

Nox é um gato preto de olhos azul-claros criado para o Pets. Quando está sentado, pisca e enrola a cauda nas patas. Também corre, salta e dá uma cambalhota antes de voltar a sentar.

[Guia de edição, geração e testes](DOCUMENTACAO.md) · [Condições de uso](LICENSE)

## Comece aqui

Escolha onde quer usar Nox. Para adicionar o pet, basta ter o PNG correspondente e acesso ao recurso Pets. Python só é necessário para editar e gerar os arquivos.

| Onde usar | Arquivo para baixar | Guia |
| --- | --- | --- |
| ChatGPT no computador, com Codex ou Work | [Nox.png](Nox.png) | [Configurar no desktop](#desktop) |
| ChatGPT no navegador | [Nox-web.png](Nox-web.png) | [Enviar pelo navegador](#web) |

A versão para a web mantém os 57 quadros das nove animações. As 16 direções do olhar ficam no arquivo completo para desktop.

**Como baixar pelo GitHub** — Abra o arquivo da tabela e clique em **Download raw file** (ícone de download). Se baixou o projeto em ZIP, extraia a pasta e procure o PNG na raiz. Preserve a resolução e a transparência. Os GIFs e o vídeo servem para visualizar os movimentos.

<a id="desktop"></a>

## Adicionar no ChatGPT para Windows ou macOS

1. Abra o aplicativo e entre em **Configurações → Pets**. Se Nox já estiver na lista, selecione o pet e pule para o passo 5.
2. Clique em **Criar pet** (*Create pet*). O aplicativo abre uma conversa de criação. Se você usa o plugin **Pets** no Codex ou em Work, também pode selecioná-lo com `@Pets` em uma conversa.
3. Anexe **`Nox.png`** como arquivo e envie a mensagem abaixo. Ela pede o reaproveitamento da arte existente.

   > Quero adicionar um pet chamado Nox. O PNG anexado já contém a sequência completa de quadros. Valide o arquivo e use a arte original, preservando a transparência e os movimentos. Se já houver um pet com esse nome, pergunte antes de substituir ou criar uma cópia. Se o formato não for aceito, avise antes de gerar novas imagens.

4. Quando a criação terminar, volte a **Configurações → Pets**, clique em **Atualizar** (*Refresh*) e escolha **Nox**.
5. Digite `/pet` no aplicativo para exibir o companheiro. Se já estiver visível, o mesmo comando o oculta.

**Como conferir** — Arraste o pet para posicioná-lo e observe a piscada em repouso. O aplicativo escolhe as animações conforme a atividade. A prévia deste README reúne todas em sequência.

<a id="web"></a>

## Adicionar no ChatGPT pelo navegador

1. Abra o ChatGPT e acesse **Configurações → Personalização → Pet → Selecionar pet**.
2. Se a opção estiver disponível, clique em **Enviar pet** (*Upload pet*) e escolha **`Nox-web.png`**.
3. Selecione **Nox** na lista. O pet aparece nas conversas compatíveis. A janela flutuante e o comando `/pet` pertencem ao aplicativo de desktop.

A criação local no computador não sincroniza automaticamente com a web. Para usar nos dois ambientes, faça o envio separado pelo navegador.

## Dicas de uso

| Quero… | Como fazer no desktop |
| --- | --- |
| Alternar entre Luna e Nox | Adicione cada um pelo seu próprio repositório. Depois escolha o companheiro em **Configurações → Pets**. |
| Mudar o tamanho | Em **Pets**, abra **Personalizar** e ajuste **Tamanho do pet**. |
| Abrir os controles | Use **Windows + Alt + P** no Windows ou **Option + Espaço** no macOS. |
| Ocultar sem excluir | Clique com o botão direito no pet e escolha **Ocultar**. |

### Se algo der errado

- **O pet fica parado.** Confira se o sistema está com movimento reduzido. No Windows, veja **Configurações → Acessibilidade → Efeitos visuais → Efeitos de animação**. No macOS, procure **Reduzir movimento** em Acessibilidade. Mude a preferência apenas se for confortável para você.
- **O envio foi recusado.** Confira o nome do arquivo na tabela. A web aceita PNG ou WebP transparente de 1536 × 1872 pixels com até 20 MiB. Uma captura de tela ou um quadro isolado não contém a animação.
- **Não encontro Pets ou Criar pet.** Atualize o aplicativo e confira as permissões do espaço de trabalho. Uma organização pode restringir a criação de pets personalizados.

Consulte o [guia oficial de Pets da OpenAI](https://learn.chatgpt.com/docs/pets?surface=app) para ver os controles disponíveis em cada plataforma.

## Galeria

| Descanso | Corrida | Cambalhota | Olhar |
| :---: | :---: | :---: | :---: |
| ![Nox piscando](previas/idle.gif) | ![Nox correndo](previas/running-right.gif) | ![Nox rolando](previas/failed.gif) | ![Nox olhando ao redor](previas/olhar.gif) |

[Sequência completa](previas/Nox.gif) · [Vídeo](previas/Nox.mp4) · [Todos os quadros](previas/Quadros.png) · [Direções do olhar](previas/looks.png)

<details>
<summary><strong>Mapa dos quadros e das animações</strong></summary>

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

</details>

<details>
<summary><strong>Manutenção do projeto e testes</strong></summary>

## Gerar e testar as prévias

Execute os comandos na raiz do repositório. O fluxo foi testado com Python 3.14.11.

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

</details>

## Autoria e condições de uso

© 2026 **Wesley Marchi**. As ilustrações foram geradas com auxílio de IA.

Você pode usar, copiar, modificar e compartilhar o Nox **apenas para fins não comerciais**. A [licença](LICENSE) abrange o código, a documentação, as ilustrações, os quadros de animação, as imagens, os GIFs e os vídeos.

- **Uso privado.** Se você usa o Nox sem publicá-lo, exibi-lo em público ou distribuí-lo, pode dispensar o crédito.
- **Publicação, exibição pública ou distribuição.** Dê crédito legível a **Wesley Marchi** como criador do projeto Nox, mesmo que use apenas parte do material ou uma versão modificada. Coloque o crédito em um local fácil de encontrar, como a descrição da publicação ou o README.
- **Redistribuição de arquivos.** Mantenha o aviso de direitos autorais, inclua a [licença](LICENSE) e indique se você modificou os arquivos.
- **Uso comercial proibido.** Mesmo com crédito, você não pode vender os arquivos, incluir o Nox em produtos ou serviços pagos nem usá-lo em publicidade ou conteúdo monetizado.

### Exemplo de crédito

> Nox — projeto de Wesley Marchi
