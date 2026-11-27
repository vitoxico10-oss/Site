## Pesquisa — soluções e informação para compradores industriais

Consulta pública realizada em **27/11/2026**. Este levantamento cobre alimentação/lacticínios/bebidas, equipamentos industriais, fundição e pós-venda. Não houve edição de `/home/vitoria/redesign-arsopi`, instalação, publicação, abertura de servidor, preenchimento de formulários ou contacto com a empresa.

**Distinção essencial:** “a página declara” significa informação publicada pela empresa, não confirmação independente de capacidade atual, disponibilidade, desempenho contratual ou certificação vigente.

## 1. Inventário das fontes efetivamente lidas e das falhas

Foram lidas **41 páginas HTML oficiais**, identificadas com os endereços exatos nas matrizes da secção 2:

| Área | Páginas lidas |
|---|---:|
| Alimentar e catálogo de lacticínios | 25 |
| Industrial e respetivas referências | 6 |
| Fundição | 4 |
| Pós-venda e pedido de assistência | 4 |
| Materiais gerais e códigos/software | 2 |

Também foram obtidos e lidos textualmente **três endereços de PDF**, discriminados em 2.6.

### URL inacessível efetivamente testado

- **HTTP 404:** https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/medicao-do-leite/
- A página de medição está acessível pelo endereço legado, efetivamente lido:  
  https://www.arsopi.pt/pt/catalogo/detalhes_produto.php?id=6

### Ligações descobertas, mas não lidas nem classificadas como indisponíveis

Estas variantes aparecem na navegação/conteúdo oficial e merecem auditoria de migração; a sua presença não confirma equivalência nem erro:

- http://www.arsopi.pt/pt/gca/index.php?id=51&preview=1
- https://www.arsopi.pt/pt/alimentar-2/
- https://www.arsopi.pt/pt/alimentar-2-2-2/
- https://www.arsopi.pt/pt/catalogo/alimentar/laticinios/fabrico-de-produtos-lacteos/fabrico-de-leite-e-soro-em-po/
- https://www.arsopi.pt/en/references/others-industrial

As grafias `lacticinios` e `laticinios`, os endereços PHP, as variantes de breadcrumb e os links HTTP devem entrar num mapa de URLs antes de qualquer migração.

## 2. Matriz de factos verificáveis, fontes e limites

### 2.1 Alimentar e lacticínios

| Fonte efetivamente lida | Informação verificável publicada | Limites importantes |
|---|---|---|
| [Alimentar](https://www.arsopi.pt/pt/alimentar/) e [catálogo Alimentar](https://www.arsopi.pt/pt/catalogo/alimentar/) | Oferta de equipamentos individuais e instalações completas de processamento alimentar. Três famílias: lacticínios; cerveja/refrigerantes/sumos/águas; outros alimentos, com exemplos de café, cereais, chocolate e gelados. | Não identificam modelos, dimensões ou capacidades numéricas. Não comprovam linhas completas para cada alimento mencionado. |
| [Lacticínios](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/) | Projeto, construção, instalação e entrada em funcionamento de instalações de processamento de leite e derivados. Receção, armazenamento, UHT, pasteurização, queijo, iogurte, manteiga e CIP. A página menciona escala piloto e grandes instalações. | Sem limites numéricos gerais. O âmbito lácteo não deve ser extrapolado automaticamente para todos os setores. |
| [Leite na Produção](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/leite-na-producao/) | Equipamento para arrefecimento, clarificação e armazenamento na produção; categorias de tanques de refrigeração, postos de receção e cisternas de transporte. | É página de categoria, não ficha dimensional. |
| [Tanques de Refrigeração](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/leite-na-producao/tanques-de-refrigeracao/) | Arrefecimento do leite no local de produção. Tanque com camisa de expansão e unidade de frio; versões com ou sem limpeza CIP; referência a painel de comando CIP. | Capacidade variável sem números. Não indica temperatura, tempo de arrefecimento, potência, classe de desempenho ou liga do material. |
| [Posto de Recepção](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/leite-na-producao/posto-de-recepcao/) | Arrefecimento de volumes elevados de leite na produção, medição volumétrica, amostragem e CIP. Tanques/silos, bombas centrífugas, unidade frigorífica, permutador de placas, medição/amostragem e quadro de comando. O aquecimento CIP aproveita recuperação de calor da instalação frigorífica. | “Rápido” e “preciso” não vêm acompanhados de tempos ou tolerâncias. Sem capacidade numérica. |
| [Cisternas de Transporte do Leite](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/leite-na-producao/cisternas-de-transporte-do-leite/) | Transporte da produção para a fábrica. Geometria cilíndrica ou oval; um ou vários compartimentos independentes; dispositivos de lavagem CIP; carga/descarga. Pode integrar medição e amostragem, lateralmente ou atrás do chassis. | Sem volume, peso, homologação rodoviária, isolamento especificado ou número máximo de compartimentos. |
| [Recepção, Tratamento e Armazenagem](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/) | O dimensionamento da receção considera quantidade de leite, frequência de entregas, capacidade das cisternas e destino do leite. Enumera oito operações: medição, refrigeração, armazenagem, termização, clarificação/desnate/normalização, homogeneização, pasteurização e UHT. Comando local em painel inox ou centralizado em sala. | Não especifica caudais, dimensão da instalação, arquitetura de controlo ou normas sanitárias concretas. |
| [Medição do leite — URL PHP](https://www.arsopi.pt/pt/catalogo/detalhes_produto.php?id=6) | Medição volumétrica do leite recebido, amostragem e registo de informação. Bombagem, filtragem, desgaseificação, medidor volumétrico, amostrador e quadro de comando/registo. | Sem erro máximo, caudal, homologação metrológica ou protocolo de integração. O URL amigável testado devolveu 404. |
| [Refrigeração do leite na fábrica](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/refrigeracao-do-leite-na-fabrica/) | Permutador de placas com estrutura e placas em aço inoxidável, ligado a circuito de água refrigerada, para ajustar a temperatura do leite recebido. | Sem temperaturas de entrada/saída, caudal, potência, pressão ou duração. |
| [Armazenagem do leite](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/armazenagem-do-leite/) | Tanques e silos integralmente em inox. Alternativas de parede simples, isolamento, ou isolamento com camisa para arrefecimento/aquecimento. | Sem volume, liga, pressão admissível, acabamento superficial ou temperatura de projeto. |
| [Termização do leite](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/termizacao-do-leite/) | A página descreve **65 °C durante 15 segundos**. Conjunto com tanque de balanço, bombas, válvulas, permutador de placas inox, aquecimento, desvio de fluxo, holder tubular, tubagens e painel. Disponibilidade em estrutura monobloco. | Os números descrevem o processo publicado, não uma receita universal validada nem garantia contratual. Recuperação de calor referida qualitativamente, sem percentagem. |
| [Clarificação, desnate e normalização](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/clarificacao-desnate-e-normalizacao-do-teor-de-gordura-do-leite/) | Separadores centrífugos com descarga automática de resíduos e CIP; unidades automáticas de normalização da gordura; válvulas, tubagens e painel. | Sem eficiência de separação, teor de gordura atingível, precisão ou caudal. |
| [Homogenização do leite](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/homogenizacao-do-leite/) | Homogeneizador, válvulas, tubagens e quadro de comando; capacidade variável. | Não publica pressão, número de estágios, capacidade numérica, dimensão de glóbulos ou material. |
| [Pasteurização do leite](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/pasteurizacao-do-leite/) | Publica a notação **“73, 75°C” durante 15 segundos**, admitindo alteração do programa térmico conforme o destino do leite. Componentes semelhantes aos da termização; possibilidade de monobloco. | A notação é ambígua: não a converter sem validação em “73–75 °C” ou “73,75 °C”. Sem capacidade, recuperação térmica quantificada ou comprovação microbiológica. |
| [Tratamento UHT do leite](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/recepcao-tratamento-e-armazenagem/tratamento-uht-do-leite/) | Publica **“138, 140°C” durante 4 segundos**. Dois tanques de balanço, bombas, válvulas, permutador de placas inox, aquecimento, desgaseificador, homogeneizador, desvio de fluxo, holder, tubagens e quadro. Possibilidade de monobloco. | Preservar a ambiguidade da temperatura. Não reutilizar como promessa a expressão absoluta sobre destruição de bactérias. Não publica prazo de conservação, enchimento assético ou validação de esterilidade comercial. |
| [Fabrico de produtos lácteos](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/fabrico-de-produtos-lacteos/) | Engenharia e equipamento para quatro categorias: queijo, manteiga, iogurte, leite e soro em pó. | Página agregadora, sem especificações de cada linha. |
| [Fabrico de queijo](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/fabrico-de-produtos-lacteos/fabrico-de-queijo/) | Queijos curados, nomeadamente prato, bola e barra, e equipamento para queijo fresco. Cubas abertas manuais **até 1.000 L**; abertas mecanizadas, com agitação/corte, **1.000–10.000 L**; cubas fechadas totalmente automáticas, sem capacidade indicada. Bombas lobulares, pré-prensagem, prensas verticais/horizontais, manuseamento e lavagem de moldes/tampas, silos e transportadores. Salga, cura e acabamento. Na maturação, controlo de temperatura/humidade e possibilidade de controlo da velocidade do ar. Linhas automáticas de acabamento podem integrar manuseamento de tábuas, viragem, lavagem, plastificação e rotulagem. | Volumes são das variantes de cuba referidas, não limite geral de produção. A menção a instalações com várias centenas de milhares de litros/dia não estabelece capacidade máxima contratual. Não há parâmetros quantitativos de cura. |
| [Fabrico de manteiga](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/fabrico-de-produtos-lacteos/fabrico-de-manteiga/) | Produção descontínua com batedeiras ou contínua com máquinas dedicadas. Permutadores/arrefecedores de placas, silos, bombas positivas e máquinas de enchimento. Capacidade e automação ajustáveis. | Sem capacidade, modelos, teor de gordura, formatos ou pesos de embalagem especificados. |
| [Fabrico de iogurte](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/fabrico-de-produtos-lacteos/fabrico-de-iogurte/) | Unidades de pasteurização, homogeneizadores, tanques de preparação de leite e interligação por válvulas/tubagens/acessórios inox. Capacidade e automação ajustáveis. | Não enumera variedades de iogurte, fermentadores, enchedoras, receitas ou parâmetros de fermentação. Não completar estas lacunas por conhecimento genérico do processo. |
| [Fabrico de leite e soro em pó](https://www.arsopi.pt/pt/catalogo/alimentar/lacticinios/fabrico-de-produtos-lacteos/fabrico-de-leite-e-soro-em-po/) | A página declara parceria com **NIRO, grupo GEA**, para evaporação e secagem, incluindo fornecimento, montagem e arranque. Evaporação e secagem podem ser fornecidas separadamente. Escalas descritas como “algumas dezenas de litros/hora” e “várias dezenas de milhares de litros/hora”. Lista armazenagem, bombas, homogeneizadores, evaporadores, “Hoders tubulares”, câmaras de secagem, condutas de ar/pó, filtros de mangas, silos de pó, enchimento **25 kg** e Big-Bags, interligação e automação. | A parceria exige confirmação atual. Não transformar expressões de escala em intervalo numérico exato. Os litros/hora não são kg/h de pó. Não foi indicada capacidade do Big-Bag nem modelo de secador. |
| [Limpeza CIP](https://www.arsopi.pt/pt/alimentar/lacticinios/limpeza-cip/) | Projeto, desenvolvimento, fabrico e comercialização de instalações completas de limpeza química de equipamentos e tubagens. Capacidade, linhas, circuitos e automação adaptáveis. Tanques de parede simples/isolados, bombas, permutadores, válvulas, medidores de concentração, tubagens e quadro. | Sem reagentes, concentrações, temperaturas, tempos, caudais, consumo garantido ou validação sanitária. Não equivale a oferta confirmada de SIP. |
| [Outros equipamentos](https://www.arsopi.pt/pt/alimentar/lacticinios/outros-equipamentos/) | Equipamento avulso: marmita para requeijão; corte de queijo bola/prato/barra e tipo ilha; secadores de queijo; separadores de finos do soro; máquina de cortar manteiga. | Sem modelos ou especificações quantitativas. |
| [Cerveja, Refrigerantes, Sumos e Águas](https://www.arsopi.pt/pt/alimentar/cerveja-refrigerantes-sumos-e-aguas/) | Reservatórios, unidades de pasteurização, instalações CIP, tubagens, desgaseificadores, cubas de fermentação, tanques de transporte e sistemas de medição. | Não permite anunciar sala de brassagem, carbonatadores, enchedoras, produção de cerveja “chave na mão” ou tratamento de água completo. Sem capacidades. |
| [Outros produtos alimentares](https://www.arsopi.pt/pt/alimentar/outros-produtos-alimentares/) | Café, cereais, chocolate e gelados, segundo especificações do cliente. Tanques de processo/armazenagem, pasteurização, preparação de xaropes, doseamento de chocolate, doseamento de óleo e hidrólise de cereais. | A página não associa cada equipamento a cada alimento nem publica linhas/modelos/capacidades individuais. |

**Downloads alimentares:** não foram encontrados documentos técnicos descarregáveis nas 25 páginas lidas. As galerias remetem para fotografias, não para fichas de especificação.

### 2.2 Industrial

| Fonte efetivamente lida | Informação verificável publicada | Limites importantes |
|---|---|---|
| [Industrial](https://www.arsopi.pt/pt/industrial/) | Equipamentos para química/petroquímica, petróleo/gás, energia e celulose, dirigidos também a engenharias EPC. Construção para onshore, offshore e em skid. Categorias: tanques, colunas, permutadores de calor, reatores e outros. Declara inspeções e ensaios com estruturas e pessoal próprios. | Não foram publicados nesta página dimensões, pressões, temperaturas, pesos, capacidades ou tipos específicos de ensaio. As alegações de liderança/“maiores” clientes não foram verificadas independentemente. |
| [Tanques](https://www.arsopi.pt/pt/referencias/tanques), [Colunas](https://www.arsopi.pt/pt/referencias/colunas), [Permutadores de calor](https://www.arsopi.pt/pt/referencias/permutadores-de-calor), [Reactores](https://www.arsopi.pt/pt/referencias/reactores/) e [Outros Industrial](https://www.arsopi.pt/pt/referencias/detalhe.php?id=20) | Confirmam as categorias através de páginas de referências com galerias fotográficas. | Não identificam textualmente projetos, clientes, fluidos, ligas, códigos ou parâmetros dos equipamentos fotografados. Não são fichas técnicas. Não inferir, pelas imagens, tipologias específicas de permutador, aplicação ou capacidade. Não foram encontrados PDFs nestas páginas. |

### 2.3 Fundição

| Fonte efetivamente lida | Informação verificável publicada | Limites importantes |
|---|---|---|
| [Fundição](https://www.arsopi.pt/pt/fundicao/) | Peças em aço inoxidável, aços refratários e ligas de níquel. Pequenas/médias séries e peças unitárias; possibilidade de fornecimento tratado termicamente, decapado e totalmente mecanizado. Aplicações alimentar/bebidas, celulose/papel, têxtil, química/petroquímica, com destaque para fabricantes de bombas hidráulicas e válvulas. | “Pequena/média série” não define quantidades. Não estabelece prazos, MOQ, tolerâncias, ensaios ou certificados específicos. |
| [Produtos de fundição](https://www.arsopi.pt/pt/fundicao/produtos/) | Fornecimento direto e subfornecimento a fabricantes/engenharias. Oferta descrita para válvulas; bombas centrífugas, axiais e multiestágio; suportes/casquilhos/acessórios de fornos; aplicações em centrais térmicas, válvulas de borboleta, lamas/lodos, águas residuais e incineração. São referidas ligas resistentes à corrosão/temperatura, duplex, superausteníticas e de níquel. | O contexto é fundição. Não apresentar esta lista como prova de venda de bombas e válvulas completas, montadas e ensaiadas. Não são publicados modelos ou condições de serviço. |
| [Recursos de fundição](https://www.arsopi.pt/pt/fundicao/recursos/) | Adaptação de moldes/equipamento ao processo; moldes médios/grandes subcontratados. Moldação em areia auto-secativa: **caixa até 1.600 × 1.600 mm** e **peça de 500 kg**. **Dois fornos de indução**, **650 kg por forno**. **Um forno elétrico programável**, temperatura máxima **1.200 °C**. Mecanização convencional e CNC. | 1.600 × 1.600 mm é dimensão da caixa, não dimensão garantida de peça. 650 kg é capacidade unitária de forno, não peso máximo de peça. 1.200 °C é limite do forno de tratamento, não temperatura admissível de utilização de um fundido. Dados precisam de confirmação atual. |
| [Materiais de fundição](https://www.arsopi.pt/pt/fundicao/materiais/) | Três tabelas em HTML: designações/estrutura; composição química/contração/peso específico; propriedades mecânicas/tratamento térmico. Há famílias martensíticas, endurecíveis por precipitação, austeníticas, superausteníticas, duplex/superduplex e ligas de níquel. Declara produção adicional segundo normas ou especificações dos clientes. | Tabelas apresentam inconsistências internas e diferenças em relação ao PDF; não tratar correspondências entre designações como equivalências normativas garantidas. Ver 2.6. |

### 2.4 Pós-venda

| Fonte efetivamente lida | Informação verificável publicada | Limites importantes |
|---|---|---|
| [Pós-Venda](https://www.arsopi.pt/pt/catalogo/pos-venda/) | Assistência, manutenção, peças e acessórios, com objetivos de reduzir paragens e prolongar a utilização dos equipamentos. | Objetivos não são garantias de disponibilidade, vida útil ou desempenho. |
| [Peças e Acessórios](https://www.arsopi.pt/pt/catalogo/pos-venda/pecas-e-acessorios/) | Declara stock orientado a necessidades urgentes recorrentes, acordos comerciais com outras empresas e estrutura de entrega rápida. | Não identifica fornecedores, marcas, referências, quantidades disponíveis ou prazos. Não prometer “stock imediato” para qualquer peça, compatibilidade universal ou entrega em determinado número de horas. |
| [Assistência Técnica](https://www.arsopi.pt/pt/catalogo/pos-venda/assistencia-tecnica/) | Manutenção dos equipamentos fornecidos; apoio à resolução de problemas; estudo de alterações/melhorias; reparação e recondicionamento. | A expressão de prontidão imediata não constitui SLA. Sem horários, cobertura geográfica, assistência 24/7, atendimento remoto ou compromisso de conclusão. Não comprova manutenção indiscriminada de qualquer marca. |
| [Pedido de Assistência](https://www.arsopi.pt/pt/pedido-assistencia/) | Campos com asterisco: Nome, Telefone, E-mail, Empresa, Sector de actividade e Pedido de Assistência. Opções setoriais: Lacticínios; Vinhos e Bebidas; Química e Petroquímica; Fundição; Outros sectores. Caixa de concordância com política de privacidade. | Não foi enviado nem testado. Não há anexo visível. O consentimento não apresenta asterisco no texto extraído; validação real não verificada. “Vinhos e Bebidas” num seletor não comprova uma gama técnica específica para vinificação. |

### 2.5 Materiais gerais e referenciais de engenharia

| Fonte efetivamente lida | Informação verificável publicada | Limites importantes |
|---|---|---|
| [Materiais trabalhados](https://www.arsopi.pt/pt/quem-somos/materiais-trabalhados/) | Aço inoxidável, aço ao carbono, aço clad, duplex, especiais/refratários, níquel e ligas, cobre e ligas, titânio e alumínio. | Lista geral de construção de equipamentos: não confirma cada material para cada produto nem todos esses materiais na fundição. Sem graus ou limites. |
| [Códigos de construção e software](https://www.arsopi.pt/pt/quem-somos/codigos-de-construcao-e-software/) | Experiência declarada com ASME VIII Div. 1/menção a U Stamp, AD-Merkblätter, PD 5500, CODAP, Stoomwezen, API 650, WRC 107/297 e EJMA. Ferramentas listadas: AutoCAD/SolidWorks, COMPRESS, PV-Elite, DIMY, TEMA, TANK e Aspen Exchanger Design and Rating. | A página não comprova certificação vigente, edição normativa aplicável ou disponibilidade atual de cada ferramenta. A classificação de TEMA acompanha a lista do site, não uma validação de que seja um software específico. |

### 2.6 Downloads técnicos encontrados e efetivamente lidos

| URL exata | Resultado da leitura |
|---|---|
| https://www.arsopi.pt/fotos/editor2/arsopi_gamacaractprops.pdf | PDF acessível, três páginas com gama/designações, características e propriedades dos materiais de fundição. |
| https://www.arsopi.pt/fotos/editor2/arsopi_gamacaractprops_1_.pdf | Acessível; na consulta devolveu exatamente o mesmo conteúdo binário do PDF anterior. |
| https://www.arsopi.pt/fotos/editor2/arsopi_propriedades.pdf | Acessível; na consulta também devolveu exatamente o mesmo conteúdo binário. |

Os três têm **186.195 bytes** e o mesmo SHA-256:

`8f17f59026c879b9cef95b1ef389dbf4a33ed1f3a558b5d1522bb59a7c8dcac2`

A leitura inicial pelo WebFetch produziu texto binário ilegível; foi recuperada por **GET público e extração textual com `pdftotext`**, sem instalação de pacotes. Portanto, não são downloads inacessíveis; houve limitação inicial do leitor.

**Conteúdo e ressalvas documentais:**

- O PDF apresenta designações em colunas DIN/ASTM/UNS/outras; a tabela HTML usa cabeçalho EN.
- Os materiais entre parênteses são descritos como **semelhantes**, não equivalentes exatos.
- Composição química em `%`: concentrações máximas, salvo limites explicitados.
- Contração em `%`; peso específico em `g/cm³`.
- Propriedades: limite elástico e rotura em MPa, alongamento em %, resiliência ISO-V em joules e dureza HB.
- Propriedades mecânicas são mínimas, salvo intervalos/limites indicados.
- Valores entre colchetes são apenas orientativos e relativos a produtos laminados.
- Valores com asterisco dependem da temperatura de têmpera/revenido.
- Os metadados do PDF indicam criação em **30/03/2007**. Isto não é data de revisão técnica nem prova de atualização.
- Exemplo de divergência: o PDF contém a família **1.4361**, enquanto o HTML apresenta **1.4469/superduplex** em posição correspondente das tabelas. Ambos apresentam a inconsistência **1.4027 versus 1.4037** entre tabelas.
- Não harmonizar, corrigir ou republicar valores sem revisão de engenharia. Uma biblioteca documental deve identificar a versão e explicar que estes três links não representam três documentos distintos no resultado atual.

## 3. Organização recomendada para comprador industrial — proposta, não descrição do site atual

### Estrutura de conteúdo

**Soluções alimentares**
- Lacticínios:
  - Leite na produção: refrigeração, postos de receção, cisternas.
  - Receção e tratamento: medição, refrigeração, armazenagem, termização, separação/normalização, homogeneização, pasteurização e UHT.
  - Derivados: queijo, manteiga, iogurte, leite e soro em pó.
  - Equipamentos avulsos.
- Cerveja, refrigerantes, sumos e águas.
- Outros alimentos: café, cereais, chocolate e gelados.
- Limpeza CIP: página transversal, ligada às aplicações pertinentes.

**Equipamentos industriais**
- Página de visão geral com setores efetivamente mencionados.
- Tanques; colunas; permutadores de calor; reatores.
- Referências e equipamentos especiais.
- Materiais e referenciais de construção, com ligações para documentação validada.

**Fundição**
- Aplicações e produtos.
- Processo e recursos.
- Materiais.
- Documentação técnica.
- Pedido de orçamento para peças fundidas.

**Pós-venda**
- Assistência técnica.
- Peças e acessórios.
- Pedido de assistência separado do pedido comercial.

### Conteúdo recomendado de cada ficha

1. Aplicação e problema que o equipamento resolve.
2. Produto/fluido e posição no processo.
3. Equipamentos incluídos e limites do fornecimento.
4. Configurações efetivamente confirmadas.
5. Tabela de parâmetros aprovados por engenharia, com unidades e condições.
6. Materiais/acabamentos disponíveis **por produto**, não derivados da lista geral.
7. Interfaces e utilidades necessárias.
8. Automação: funções e integração apenas quando documentadas.
9. Limpeza, manutenção e documentação disponível.
10. Referências identificadas e autorizadas, se existirem.
11. Chamada para orçamento com o equipamento já selecionado.
12. Fonte, revisão e responsável pela aprovação técnica.

**Não criar dezenas de páginas vazias:** bebidas e outros alimentos têm conteúdo oficial relativamente curto. A abertura de páginas por aplicação só deve ocorrer quando houver informação técnica própria, validada e útil.

### SEO de conteúdo neste recorte

- Usar intenções reais: “tanques de refrigeração de leite”, “equipamentos para fabrico de queijo”, “instalações CIP”, “fundição de aço inoxidável”, “peças fundidas para bombas e válvulas”, “assistência a equipamentos de processo”.
- Estas expressões são propostas editoriais baseadas na oferta lida, **não palavras-chave com volume de pesquisa ou retorno demonstrado**.
- H1, título, descrição e URL próprios por tema; breadcrumbs e ligações entre processo, equipamento, materiais, referências e orçamento.
- Evitar páginas duplicadas para “lacticínios/laticínios” e outras variantes linguísticas. Gerir sinónimos no texto e pesquisa interna.
- Não apresentar galerias como fichas técnicas nem preencher dados estruturados com preços, avaliações, modelos ou disponibilidade inventados.
- Traduzir terminologia técnica com revisão competente; não presumir que todas as páginas e todas as especificações já existem nos cinco idiomas.
- Antes da migração, mapear URLs legadas, corrigir o percurso de medição e decidir redirecionamentos/canónicos com o responsável pelo site.

## 4. Perguntas para pedido de orçamento — campos propostos

**Todos os itens seguintes são propostas para recolher requisitos do comprador. Não afirmam capacidades, serviços ou opções disponíveis na empresa.**

### Campos gerais

- Empresa, contacto profissional, país e local da instalação.
- Setor, produto a processar e objetivo do investimento.
- Equipamento isolado, instalação nova, ampliação ou alteração de instalação existente?
- Capacidade pretendida, nominal e de pico, com unidade: L/h, kg/h, L/lote, m³ de armazenamento.
- Regime de operação: contínuo/descontínuo, horas/dia e campanhas.
- Características relevantes do produto: temperatura, viscosidade, densidade, sólidos e agressividade química.
- Requisitos de materiais, acabamento, higiene, limpeza e documentação.
- Utilidades disponíveis: eletricidade, vapor, água quente/fria, água refrigerada e ar comprimido.
- Espaço, acessos, limitações de transporte/montagem e interfaces existentes.
- Automação pretendida e integração com sistemas existentes.
- Normas/edições e requisitos legais do local de instalação.
- Prazo desejado, destino de entrega e condições comerciais pretendidas — sem os apresentar como compromisso da empresa.

### Complemento para lacticínios

- Quantidade diária recebida, frequência de entregas e dimensão das cisternas.
- Espécie/origem do leite, condições de receção e destino final.
- Armazenamento necessário e temperaturas pretendidas.
- Tratamento térmico requerido e respetiva base de validação.
- Teor de gordura e requisitos de normalização.
- Queijo: tipo, formato, peso, volume de cuba, prensagem, salga, cura e acabamento pretendidos.
- Manteiga: processo contínuo/descontínuo e apresentação final.
- Iogurte: produto final e operações que se pretende incluir.
- Pó: leite/soro de alimentação, sólidos, produção pretendida de pó, humidade final e embalagem; distinguir L/h de alimentação e kg/h de produto.
- CIP: circuitos a limpar, volume interno, sujidade/produtos, soluções disponíveis, requisitos de verificação e restrições de consumo.

### Complemento para bebidas e outros alimentos

- Bebida/alimento, composição funcional não confidencial e etapa pretendida.
- Necessidades de fermentação, pasteurização, armazenamento, transporte e medição.
- Para doseamento: produto, viscosidade e precisão requerida.
- Para xaropes/hidrólise: matérias-primas, operação pretendida e requisitos de controlo.
- Necessidades especiais, como pressão/CO₂ ou zonas classificadas, devem ser recolhidas como requisitos a avaliar — não como opções já confirmadas.

### Complemento para industrial

- Folha de dados do equipamento e descrição do processo.
- Fluido, condições normais/extremas, pressão e temperatura de operação/projeto.
- Vácuo, corrosão, erosão, sobre-espessuras e materiais exigidos.
- Código e edição, requisitos de inspeção, ensaios e documentação.
- Interfaces mecânicas, cargas, apoios e limitações dimensionais.
- Para permutadores: condições dos dois circuitos, carga térmica e perdas de carga admissíveis.
- Para skid: fronteiras do fornecimento e interfaces, sem presumir que qualquer configuração pode ser executada.

### Complemento para fundição

- Desenho/CAD e revisão; identificação de zonas críticas.
- Liga e norma/edição requeridas.
- Peso estimado do bruto e da peça acabada; envelope dimensional.
- Quantidade por encomenda, consumo anual e necessidade de amostras iniciais.
- Existência/propriedade de modelos e necessidade de adaptação.
- Tolerâncias, sobremetal, mecanização, tratamento térmico e acabamento.
- Ensaios, rastreabilidade e documentos exigidos.
- Requisitos especiais sujeitos a avaliação — não prometer conformidade automática com os valores históricos publicados.

### Complemento para assistência/peças

- Equipamento, fabricante, modelo, número de série e ano.
- Fotografia da chapa e identificação do componente, quando houver canal seguro para anexos.
- Sintoma, códigos de erro, início da ocorrência e intervenções anteriores.
- Estado operacional e paragem programada.
- Referência, quantidade, dimensões e material da peça procurada.
- Localização e urgência pretendida.
- Não recolher desenhos confidenciais ou dados pessoais desnecessários antes de existir finalidade, proteção e canal adequado.

A presença de um formulário só poderá ser descrita como “pedido recebido” depois de existir backend e verificação de entrega. Neste levantamento, isso **não foi testado**.

## 5. Riscos, desatualização, direitos e lacunas

1. **Atualidade técnica não confirmada.** Rodapé com ano atual não data o conteúdo. Recursos de fundição, parceria NIRO/GEA, stock, software e gamas precisam de confirmação pela empresa.
2. **Ambiguidades de parâmetros.** As temperaturas de pasteurização/UHT não devem ser normalizadas silenciosamente. Programas térmicos exigem validação para produto, instalação e regime aplicável.
3. **Dados de processo não são garantias.** Não publicar como desempenho garantido os tempos/temperaturas do texto, recuperação térmica “elevada”, precisão não quantificada ou alegações microbiológicas absolutas.
4. **Não confundir grandezas.** Caixa de moldação ≠ dimensão de peça; capacidade de forno ≠ peso de peça; temperatura de forno ≠ temperatura de serviço; volume de cuba ≠ produção diária; L/h de leite/soro ≠ kg/h de pó.
5. **Tabelas de materiais carecem de revisão.** Há divergências HTML/PDF, identificadores inconsistentes e referências antigas. Semelhante não significa equivalente; valores de laminados não são automaticamente propriedades garantidas de fundidos.
6. **Faltam dados essenciais para seleção.** Na maior parte da gama não há modelos, caudais, pressões, potências, consumos, dimensões, tolerâncias, acabamentos, interfaces, desenhos ou fichas. Também faltam preços, lead times, condições de fornecimento, garantias e critérios de aceitação.
7. **Pós-venda sem SLA verificável.** Não foram confirmados atendimento 24/7, cobertura territorial, prazos, assistência remota, compatibilidades de peças ou intervenção em equipamentos de terceiros.
8. **Fotografias não comprovam especificações.** As referências industriais não identificam tecnicamente os projetos. Não acrescentar clientes, materiais ou aplicações por reconhecimento visual.
9. **Escopo societário.** Não incorporar automaticamente produtos, certificados ou capacidades de outras empresas do grupo, nem transformar uma parceria histórica em representação comercial atual.
10. **Direitos e legitimidade.** Fontes públicas não concedem autorização para reutilizar fotografias, logótipos, desenhos, textos extensos ou PDFs, nem para publicar um site que pareça oficial. A autorização de marca/domínio/hospedagem não foi verificada nesta pesquisa.
11. **Downloads incompletos no recorte.** Só foram identificados os três links de fundição, atualmente duplicados. Isto não prova que não exista outra documentação no site; manuais, fichas atuais e desenhos devem ser solicitados por canal autorizado.
12. **Pesquisa não é validação funcional.** Não foram auditados entrega de formulários, backend, política de tratamento de dados, pagamentos, produção, homologações ou funcionamento físico de equipamentos. O levantamento é base editorial e de requisitos, não validação de engenharia nem autorização para publicar.