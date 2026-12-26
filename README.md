# Reconquered em português do Brasil

**[Baixar a RC4 completa (850 MiB)](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases/download/v1.0.0-rc.4/Reconquered-PTBR-v1.0.0-rc.4-completo.zip)** · [Notas da RC4](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases/tag/v1.0.0-rc.4) · [English guide for translators](docs/TRANSLATORS_GUIDE.md)

Tradução comunitária das 20 missões de Reconquered para Caesar III. Inclui 198 mensagens,
os títulos e descrições das missões e nomes de cidades no mapa do Império.
Você pode jogar só com o texto traduzido ou incluir vozes e músicas.

A RC4 corrige duas falas trocadas em Mileto. **Vinho e Saúde** e **Praça Liberada**
agora usam as gravações correspondentes. Os áudios são os mesmos da RC3.
A revisão das 20 missões em jogo continua em andamento.

## Pacotes da RC4

Escolha **um único ZIP**. Todos incluem o texto em português. Ao instalar outra
variante, o gerenciador substitui o pacote anterior de `pt-BR`.

| Baixar ZIP | Falas | Músicas | Tamanho aproximado |
|---|---:|---:|---:|
| [Completo](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases/download/v1.0.0-rc.4/Reconquered-PTBR-v1.0.0-rc.4-completo.zip) | 197 | 10 | 850 MiB |
| [Texto e vozes](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases/download/v1.0.0-rc.4/Reconquered-PTBR-v1.0.0-rc.4-texto-vozes.zip) | 197 | — | 455 MiB |
| [Texto e músicas](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases/download/v1.0.0-rc.4/Reconquered-PTBR-v1.0.0-rc.4-texto-musicas.zip) | — | 10 | 395 MiB |
| [Somente texto](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases/download/v1.0.0-rc.4/Reconquered-PTBR-v1.0.0-rc.4-texto.zip) | — | — | 88 KiB |

[Conferir os downloads com SHA-256](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases/download/v1.0.0-rc.4/SHA256SUMS.txt) · [Todas as versões](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases)

## Como instalar no Windows

Você precisa de uma cópia de Caesar III, da [campanha Reconquered](https://caesar3.heavengames.com/downloads/showfile.php?fileid=2243)
e do [Claudius Beta 1 para Windows x64](https://github.com/csfreitas/claudius/releases/tag/v0.1.0-beta.1).
Os pacotes foram preparados para a versão pública da campanha identificada por `fileid=2243`.
Guarde uma cópia de seus saves antes de testar. O gerenciador dispensa Python.

1. Extraia o ZIP do **Claudius** em uma pasta nova e abra `Claudius.exe`.
   Use **Verificar instalação** e, se necessário, **Localizar jogo** para indicar a pasta de `c3.eng`.
2. Clique em **Adicionar campanha**. Se baixou a **campanha** em ZIP, extraia o arquivo
   e selecione `Settings.xml`. Se já tem um arquivo `.campaign`, selecione-o diretamente.
3. Selecione Reconquered e clique em **Instalar ou atualizar ZIP**.
   Abra o **ZIP da tradução sem extrair** e confirme a instalação de `pt-BR`.
4. Em **Texto**, selecione `pt-BR`. Em **Voz** e **Música**, escolha **Seguir texto**
   para usar o que veio no ZIP ou **Original** para manter o áudio da campanha.
   Clique em **Aplicar idiomas**.
5. Clique em **Jogar** e selecione **Campanha Reconquered** dentro do jogo.
   Para mudar os idiomas depois, abra **Traduções** na seleção de campanhas.

Se o gerenciador estiver em inglês, mude o idioma no canto superior direito.
A música do pacote toca nas introduções e vitórias. A mensagem `epithets`
de Brundisium tem apenas texto.

## Atualizar ou remover

- **Já usa o gerenciador?** Selecione a campanha e abra a variante desejada em
  **Instalar ou atualizar ZIP**. Confira as três escolhas de idioma. Para ouvir a
  correção de Mileto, use **Completo** ou **Texto e vozes**.
- **Usou o instalador antigo ou copiou arquivos à mão?** Use uma cópia limpa
  da campanha no gerenciador. Preserve o perfil antigo e os backups.
  Se for restaurar a instalação antiga, siga as instruções da
  [versão que instalou](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/releases)
  e use o desinstalador correspondente. Evite misturar os dois métodos.
- **Quer voltar ao original?** Escolha **Original** nos canais desejados e aplique.
  Para retirar a tradução, selecione `pt-BR` em **Texto** e clique em **Remover pacote**.
  O gerenciador guarda a versão anterior no histórico do perfil.

Se o gerenciador recusar a versão da campanha, confira o arquivo original e a
campanha selecionada. Consulte as [limitações conhecidas](KNOWN_ISSUES.md).

## Testes e contribuições

[Relatar um problema](https://github.com/csfreitas/augustus-caesar3-reconquered-ptbr/issues/new/choose) ·
[Checklist de testes](COMMUNITY_QA_CHECKLIST.md) · [Cobertura](TRANSLATION_COVERAGE.md) ·
[Como contribuir](CONTRIBUTING.md) · [Direitos de uso](LICENSE-NOTICE.md)

O [Claudius](https://github.com/csfreitas/claudius) fornece o editor e o gerenciador para
campanhas personalizadas. Este projeto mantém a tradução brasileira de Reconquered.
Os pacotes incluem apenas os textos e áudios da tradução. Obtenha o jogo e a campanha separadamente.
