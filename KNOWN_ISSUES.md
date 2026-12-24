# Limitações conhecidas da RC4

- Os quatro ZIPs foram testados com o gerenciador do Claudius Beta 1 para
  Windows x64 e a campanha pública Reconquered (`fileid=2243`). Não há validação
  desses ZIPs no Augustus estável ou em outras plataformas.
- O gerenciador verifica o modelo da campanha. Outra revisão pode precisar de
  um novo pacote. Se o programa recusar o ZIP, confira a versão antes de continuar.
- Cada instalação substitui o pacote anterior do mesmo idioma e mantém uma cópia
  no histórico. O completo contém cerca de 960 MiB de áudio descompactado.
  Reserve espaço para o ZIP, a instalação e as versões anteriores.
- Instalações antigas feitas diretamente na campanha podem afetar o conteúdo
  original usado quando um canal fica sem tradução. Para migrar, use uma cópia
  limpa da campanha e siga o [guia de instalação](README.md).
- Ao exportar o modelo da campanha original, a Beta 1 registrou
  `update_text_blob_link` antes da leitura da tradução. O modelo gerado passou
  na conferência e as instalações terminaram. Se a exportação falhar, anexe o
  trecho do log e informe a versão da campanha.
- A revisão em jogo das 20 missões continua pendente, inclusive fontes, layout,
  sincronização, pronúncia e vitória. Os testes automatizados verificam as
  associações das falas e a integridade dos arquivos.
- `Ç`, `Ã` e `Õ` podem apresentar problemas em fontes/telas específicas;
  QA-FONT-01 continua separado da revisão dos textos.
- `deno.png`, referenciada pela fonte inglesa de RC03, não foi encontrada no
  baseline local examinado. Não foi substituída por outra imagem arbitrariamente.
- `coins.png` em RC13 contém inglês desenhado. Não foi localizada nem é
  redistribuída por este pacote. O inventário visual dos assets não é exaustivo.
- Foram localizadas 54 ocorrências imperiais; 85 outras grafias ainda aguardam
  revisão editorial. Veja [TERMINOLOGY.md](TERMINOLOGY.md).
- Falas e músicas não foram regravadas. Ajustes recentes de terminologia podem
  divergir do áudio existente; isso requer revisão auditiva, não está aprovado
  automaticamente pelo hash. `RC02/epithets` é deliberadamente apenas texto.
- As músicas são derivadas das prévias MP3 fornecidas pela EasyMusic e entregues
  em WAV após ajuste de nível; uma futura fonte WAV oficial poderá substituí-las.

Veja a [cobertura](TRANSLATION_COVERAGE.md) e o [roteiro de testes](COMMUNITY_QA_CHECKLIST.md).
