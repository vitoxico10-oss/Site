## Parecer

A pesquisa é uma boa base editorial, mas **ainda não é uma especificação de engenharia, comprovação de certificações atuais nem autorização para publicar**. As principais correções são: reconhecer o fornecimento integrado explicitamente anunciado para lacticínios; incorporar a leitura dos certificados; distinguir melhor as empresas do grupo; e separar preparação de SEO de ativação pública.

Revisão exclusivamente de leitura: consultei fontes oficiais selecionadas, ficheiros do projeto e os dez documentos de qualidade. Os documentos oficiais recuperados coincidem, por SHA-256, com as cópias locais. Não editei ficheiros, iniciei servidor, enviei formulários ou publiquei.

## 1. Correções com evidência

### 1.1 O fornecimento integrado está documentado para lacticínios

A [página oficial de lacticínios](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/) menciona expressamente:

- “fábricas chave na mão”;
- “linhas automáticas completas”;
- “montagem e arranque”.

Também atribui à Arsopi participação na conceção e desenvolvimento do projeto e no fabrico dos equipamentos.

**Correção:** não apresentar o fornecimento integrado/automatizado como totalmente sem lastro. Há suporte documental **específico para lacticínios**, embora continue necessário confirmar o âmbito contratual atual, exclusões, interfaces e responsabilidades.

A [página Industrial](https://www.arsopi.pt/pt/industrial/), por outro lado, apresenta o fabrico de equipamentos para engenharias/EPCs, incluindo configurações onshore, offshore e em skid. Não estabelece que a Arsopi execute todas as funções de EPC.

**Consequência editorial:** separar três propostas:

1. Equipamento ou instalação de processo lácteo, com âmbito integrado anunciado.
2. Fabrico de equipamentos industriais para clientes industriais e engenharias.
3. Especialidades das outras empresas do grupo.

Não extrapolar “chave na mão” a toda a oferta, nem interpretar o destaque da Tecnocon em automação como prova de que a Arsopi nunca inclui automação num fornecimento.

### 1.2 A limitação de leitura dos certificados pode agora ser encerrada

Os JPGs permitem verificar datas e condições, mesmo quando os nomes dos ficheiros são antigos.

| Documento oficial | Leitura documental | Tratamento recomendado |
|---|---|---|
| [APCER](https://www.arsopi.pt/fotos/editor2/apcer_2015.jpg) e [IQNET](https://www.arsopi.pt/fotos/editor2/iqnet_2015.jpg) | Emissão em 17/11/2021; prazo até 19/12/2024. O reconhecimento IQNET está ligado ao certificado original e não deve ser usado isoladamente. | Cópias com prazo encerrado relativamente à data da pesquisa. Não demonstram ausência de renovação. |
| [TÜV — AD 2000 HP0/HP100R](https://www.arsopi.pt/fotos/editor2/pressure_equipment_directive_97_23_ec.jpg) | Emissão em 22/02/2024; prazo até 21/02/2027; referência à Diretiva 2014/68/EU. | O nome `97_23_ec` não descreve a versão contida na imagem. Não equivale a aprovação universal dos produtos ou de qualquer módulo PED. |
| [TÜV — fabricante de materiais/PED/W0](https://www.arsopi.pt/fotos/editor2/pressure_equipment_directive_97_23_ec_annexi_section_42.jpg) | Emissão em 21/02/2024; prazo até 31/03/2027; PED, Anexo I §4.3, AD 2000 W0 e EN 764-5 §4.2. Exige auditoria anual. Remete o âmbito detalhado para um anexo. | O nome `section_42` não invalida o conteúdo. Faltam o anexo e confirmação da manutenção das condições. Não chamar genericamente “certificação PED de todos os equipamentos”. |
| [TÜV — EN ISO 3834-2](https://www.arsopi.pt/fotos/editor2/en_iso_3834-2_2013.jpg) | Emissão em 22/02/2024; prazo até 21/02/2027. | Data impressa não comprova situação atual junto do emissor. |
| [ASME U](https://www.arsopi.pt/fotos/editor2/asme_u_2016.jpg), [U2](https://www.arsopi.pt/fotos/editor2/asme_u2_2016.jpg) e [S](https://www.arsopi.pt/fotos/editor2/asme_s_2016.jpg) | Autorização em 31/07/2022; prazo até 31/07/2025. U refere recipientes sob pressão; U2, classes 1 e 2; S, fabrico/montagem de caldeiras de potência. | Cópias históricas, com âmbitos diferentes. Não anunciar autorizações vigentes a partir delas. |
| [National Board](https://www.arsopi.pt/fotos/editor2/asme_nb_2019.jpg) | Emissão em 15/07/2016; revisão em 20/06/2022. Vigência condicionada à manutenção de autorização ASME válida. | Não classificar como autorização perpétua ou independente da ASME. |
| [Carta SGS/SMETA](https://www.arsopi.pt/fotos/editor2/smeta_4.jpg) | Regista auditoria realizada em fevereiro de 2019; emissão em 23/05/2019; prazo indicado até 23/05/2022. | Carta histórica ligada a auditoria de abastecimento responsável. Não é certificação ISO, certificação de produto nem prova de relação comercial atual com a Nestlé. |

**Outra divergência relevante:** a carta SGS usa a forma societária “S.A.”, enquanto os outros documentos e o portal usam “Lda.”. Não harmonizar silenciosamente nem inferir uma transformação societária.

Estas datas e ressalvas **já estão incorporadas** em `/home/vitoria/redesign-arsopi/certificates.js:8–175`. O trabalho remanescente é obter confirmação, documentos atuais e anexos — não reconstruir a biblioteca como se ela estivesse ausente.

### 1.3 A divergência de área já afeta o conceito existente

Confirmei diretamente:

- [Instalações e equipamentos](https://www.arsopi.pt/pt/quem-somos/instalacoes-e-equipamentos/): **141.500 m² de área total** e **35.000 m² cobertos**.
- [Grupo](https://www.arsopi.pt/pt/o-grupo/): **141.500 m² descobertos** e **35.000 m² cobertos**.

O conceito apresenta “141.500 m² — Área total” em `/home/vitoria/redesign-arsopi/index.html:63`, reproduzido pelo JavaScript nos idiomas.

**Correção prioritária:** retirar esse indicador da apresentação comercial até esclarecer a definição, ou identificá-lo explicitamente como informação de uma determinada fonte em conflito com outra. “Não verificado independentemente” não explica, sozinho, uma contradição conhecida. Não somar as áreas por suposição.

### 1.4 TEMA deve sair da categoria inequívoca de software

A [página da Arsopi](https://www.arsopi.pt/pt/quem-somos/codigos-de-construcao-e-software/) coloca TEMA na lista de software. A [fonte oficial TEMA](https://tema.org/standards/) apresenta os TEMA Standards como normas para permutadores tubulares.

**Correção:** estruturar separadamente códigos, normas/referenciais técnicos, ferramentas de cálculo/CAD e autorizações documentadas. Se a empresa pretendia referir uma aplicação específica, pedir o nome completo. Não inventar um software chamado TEMA nem transformar todos os referenciais listados em certificados.

### 1.5 O formulário é demonstrativo, mas existe uma saída para um destinatário real

Em `/home/vitoria/redesign-arsopi/script.js:486–515`, o site prepara um rascunho e um `mailto:` para o endereço público da Arsopi. Não há envio pelo site nem confirmação de entrega.

**Correção de descrição:** não dizer simplesmente “formulário sem funcionamento”. Funciona como **gerador local de rascunho**, com abertura opcional de uma aplicação externa que poderá enviar a mensagem por decisão do visitante. Isso não constitui um canal de leads implementado ou aprovado.

Não usar esse endereço como destinatário de testes automatizados. Não converter a mensagem de rascunho em “pedido recebido”.

### 1.6 As ambiguidades alimentares e as rotas quebradas estão confirmadas

- [Pasteurização](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/pasteurizacao-do-leite/): publica “73, 75°C”, durante 15 segundos.
- [UHT](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/tratamento-uht-do-leite/): publica “138, 140°C”, durante 4 segundos.

Não converter essas notações em intervalos ou números decimais. Na nova redação comercial, é preferível omitir o programa numérico até validação, em vez de perpetuar uma ambiguidade operacional.

Também confirmei:

- `/pt/politica-de-privacidade/`: HTTP 404.
- `/pt/aviso-de-privacidade/`: HTTP 200.
- URL amigável de medição do leite indicada na pesquisa: HTTP 404.
- [URL PHP de medição](https://www.arsopi.pt/pt/catalogo/detalhes_produto.php?id=6): HTTP 200.

São elementos do inventário de migração, não autorização para alterar o domínio oficial.

## 2. Lacunas remanescentes para engenharia e compras

Os campos sugeridos são abrangentes, mas falta transformar a investigação num **processo de seleção e aprovação**, não apenas num formulário extenso.

| Lacuna | Informação a obter |
|---|---|
| **Fronteiras do fornecimento** | Quem projeta, fabrica, integra, transporta, descarrega, monta, comissiona e valida; utilidades, fundações, eletricidade e automação incluídas/excluídas; entidade contratante. |
| **Conformidade por equipamento** | País de instalação, condições de projeto, referencial/edição e requisitos de avaliação aplicáveis. Para pressão, recolher os dados necessários à classificação técnica; não fazer classificação automática pelo formulário. |
| **Desempenho e aceitação** | Capacidade nominal/pico, condições do produto, utilidades, consumos e método de verificação; FAT/SAT, documentação, responsabilidades e critérios de aceitação quando contratados. |
| **Higiene alimentar** | Materiais em contacto, vedantes, acabamento, drenagem, limpeza e validação requerida. Não assumir certificação EHEDG/3-A, conformidade universal para contacto alimentar ou disponibilidade de SIP. |
| **Fundição** | Estado bruto/acabado, tolerâncias, sobremetais, zonas críticas, propriedade dos modelos, ensaios, rastreabilidade e documentação exigida. Liga semelhante não é equivalência garantida. |
| **Compra e logística** | Prazo sujeito a proposta, embalagem, entrega, transporte/içamento, garantias, exclusões, idioma dos manuais/dossier e condições comerciais. |
| **Pós-venda** | Equipamentos abrangidos, território, horários, canal de triagem, peças identificáveis e prazos efetivamente aprovados. |
| **Gestão editorial** | Fonte, data de revisão, responsável técnico, aprovação e próxima revisão por alegação/documento. Um rodapé anual não substitui esse controlo. |

Todos estes itens são **requisitos a esclarecer**, não serviços ou capacidades já demonstrados.

### Distinções que devem permanecer explícitas

- Arsopi-Thermal: especialidade publicada em permutadores **de placas**. Não transferir automaticamente a sua gama para a Arsopi.
- Tecnocon: especialidade em automação industrial. Identificar participação e responsabilidade quando houver solução conjunta.
- Fundição de componentes para bombas/válvulas: não significa oferta de máquinas completas.
- Recursos de inspeção internos: não significam laboratório acreditado nem serviços laboratoriais comerciais independentes.
- Autorização/certificação de sistema ou fabricante: não comprova a conformidade de cada produto entregue.
- Escritório, representação comercial, destino histórico de exportação e fábrica são categorias diferentes.
- O âmbito de um certificado histórico não é, por si só, catálogo comercial atual.

**Formulário recomendado:** entrada curta por necessidade, detalhes condicionais e opção “não sei/preciso de apoio”. Desenhos e informação confidencial devem passar para uma segunda fase, por canal seguro e aprovado.

## 3. SEO: preparar agora, ativar apenas no contexto autorizado

### Preparável em ambiente privado

- Arquitetura e redação original para Alimentar, Industrial, Fundição, Engenharia/Capacidade, Qualidade e Pós-venda.
- Páginas próprias quando houver conteúdo útil; não multiplicar páginas por sinónimos.
- HTML semântico, títulos, navegação por ligações, acessibilidade, imagens otimizadas e inventário de URLs.
- Modelo de revisão técnica e tradução.

### Correção importante sobre os cinco idiomas

O código atual usa `?lang=en`, `?lang=fr`, etc. **Parâmetros de consulta podem identificar URLs distintas**; não são equivalentes a fragmentos `#` nem obrigam, por si só, a reconstruir o projeto.

Contudo, o seletor depende de JavaScript e não substitui ligações rastreáveis para todas as versões. Para produção, preferir HTML estático gerado por idioma, com `<a href>`, ou outra implementação verificada que entregue/renderize corretamente cada URL. O Google pode executar JavaScript, mas isso não torna um seletor garantia de descoberta. Ver [orientações oficiais de JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics).

Não é obrigatório lançar todas as páginas nos cinco idiomas. Segundo a [documentação de versões localizadas](https://developers.google.com/search/docs/specialty/international/localized-versions), relacionar apenas traduções correspondentes existentes, com autorreferência e reciprocidade. Não apontar todas as traduções para português como canonical por padrão.

### Dependente de domínio e publicação aprovados

- URLs absolutas finais, canonical, `hreflang`, sitemap e metadados sociais.
- Remoção controlada de `noindex`.
- Search Console e submissão do sitemap por conta autorizada.
- `Organization`, contactos, logótipo e perfis correspondentes à entidade realmente representada.
- Redirecionamentos do portal antigo apenas com controlo/autorização desse portal.

Autorização de marca e domínio são dependências de legitimidade e operação; não devem ser apresentadas como requisitos técnicos de SEO impostos pelo Google.

O `noindex` atual de `/home/vitoria/redesign-arsopi/index.html:7` e `/home/vitoria/redesign-arsopi/certificados.html:7` é coerente com um conceito. **Não é controlo de acesso.** Proteger pré-produção e ativos por autenticação; não combinar bloqueio por `robots.txt` com a expectativa de que o robô leia `noindex`. Fontes: [controlo do conteúdo partilhado](https://developers.google.com/search/docs/crawling-indexing/control-what-you-share) e [regras de noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing).

Se houver migração oficial, mapear páginas e ficheiros, aplicar redirecionamentos permanentes relevantes e monitorizar. O Google recomenda mantê-los pelo menos um ano. Publicar um domínio independente não transfere autoridade nem constitui automaticamente migração do oficial. Ver [documentação de mudança de URLs](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes).

Não há evidência de volume de pesquisa, retorno ou ranking para as palavras-chave propostas.

## 4. Prioridades implementáveis

### P0 — Resolver antes de divulgação pública ou captação

1. Definir se o destino é site oficial autorizado ou demonstração independente.
2. Confirmar operador, direitos de marca/ativos/documentos, domínio, alojamento e responsáveis pelas contas.
3. Confirmar canal de leads e finalidade do tratamento.
4. Retirar alegações contraditórias da apresentação comercial e validar documentos atuais.
5. Manter a demonstração protegida enquanto estas decisões estiverem abertas.

### P1 — Ampliar conteúdo sem inventar oferta

- Criar primeiro as páginas-mãe das áreas e fichas realmente sustentadas.
- Separar produto, processo, serviço e empresa do grupo.
- Acrescentar limites do fornecimento e critérios de seleção úteis ao comprador.
- Preservar os avisos documentais existentes.
- Definir aprovação técnica e linguística antes de expandir traduções.

### P2 — Tornar a operação funcional

Um site institucional pode continuar estático; CMS, base de dados e novo framework não são obrigatórios.

Para recolher pedidos, é necessário **backend ou prestador aprovado**, com validação no servidor, proteção contra abuso, segredos fora do frontend, estados verdadeiros e destino operacional testado. Distinguir aceitação pelo sistema de entrega por email. Configurar remetente autorizado; não falsificar o endereço do visitante como remetente.

Anexos exigem armazenamento não público, limites, controlo de acesso, verificação e retenção. A política deve refletir prestadores, logs e fluxos reais. CMP/analítica são decisões condicionais: não acrescentar rastreamento ou um banner fictício apenas para aparentar conformidade.

### P3 — Publicar com verificação e recuperação

- DNS, HTTPS, domínio preferido e renovação sob responsabilidade definida.
- Testes de navegação, idiomas, formulários, acessibilidade, mobile, ficheiros e respostas HTTP.
- Backup, rollback, monitorização e responsáveis por incidentes.
- Manifesto de publicação: não carregar indiscriminadamente ZIPs, capturas e documentação de trabalho presentes na pasta.
- Testes de contacto com dados sintéticos e destinatários autorizados.
- Ativação final de indexação apenas nas páginas aprovadas.

**Estado final:** há base suficiente para preparar uma ampliação técnica substancial. Permanecem sem confirmação autorização, operador, infraestrutura, receção de leads, capacidades atuais, anexos/renovações documentais e aprovação editorial. Não foi realizada auditoria de execução de cookies, entrega de mensagens, conformidade jurídica ou desempenho em produção.