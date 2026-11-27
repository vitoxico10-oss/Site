# Verificação — site institucional Arsopi

## Resultado atual

A ampliação atual é gerada em `public/`, com 16 páginas de conteúdo, mapa do site e página de erro em PT/EN/FR/ES/RU: 90 páginas localizadas, além das entradas de compatibilidade. O utilizador confirmou autorização para os ativos e escolheu manter o formulário como preparação local, sem envio.

O conteúdo antigo e suas verificações estão preservados abaixo como histórico. A porta 8630 serve essa versão anterior, que também recebeu o botão laranja e o menu ampliado; a versão completa usa o preview `arsopi-completo`, porta 8631. Nenhuma publicação externa foi efetuada e o domínio original não foi alterado.

### Verificações da ampliação

- `build.py` e `verify.py`: 93 HTMLs, 17 grupos de páginas informativas nos cinco idiomas, 133 arquivos públicos; sem erros de links, assets, IDs, H1, metadados, referências ARIA, integridade ou sintaxe CSS no teste estático.
- Todos os 90 endereços localizados foram requisitados no navegador; conteúdo, idioma e H1 presentes. Os status das páginas de erro são exercitados separadamente pelo servidor de preview.
- SEO de produção exercitado em memória: 85 canonicals próprios e únicos, alternates recíprocos/autorreferentes, `x-default` português e JSON-LD válido. A origem de teste nunca foi gravada na saída pública. O domínio final ainda depende da hospedagem; preview permanece `noindex` e sitemap sem URLs fictícias.
- Headers CSP, `nosniff`, Referrer-Policy e `X-Robots-Tag` observados em respostas locais. Página inexistente retornou HTTP 404 com a página de erro; PDF retornou HTTP 200, `application/pdf`, 186.195 bytes. A falha 404 deliberada aparece no console/rede de testes e não é um recurso quebrado.
- Dez documentos abertos no novo visualizador em português, inglês, francês, espanhol e russo, com dimensões originais e descrições localizadas. Zoom, fechamento/cancelamento nativo e retorno de foco foram exercitados; em russo a 320 px, zoom contido e sem overflow de página/diálogo, fechamento 44 × 44 px e ações de pelo menos 48 px.
- Filtro ASME encontrou quatro documentos, incluindo National Board pela descrição; pesquisa inexistente mostrou estado vazio; limpar restaurou a biblioteca. Filtros não transmitem a pesquisa.
- Briefing em PT e ES: quatro erros no vazio, foco no nome, rascunho válido, detalhes opcionais e orientações por setor. Texto parecido com HTML permaneceu texto; nenhum fetch/XHR foi gerado pelo formulário. Alterar dados ocultou e limpou o rascunho antigo.
- Navegação e conteúdo traduzido presentes no HTML sem execução de scripts; menu e idiomas usam links reais. Formulário sem JS permanece desativado. A desativação global de JS não foi exercitada no navegador.
- Testes visuais incluíram desktop 1440 px, tablet 768 px e celular 320/375 px. Um título russo longo causava overflow em 320 px; corrigido com quebra de palavras. Após a correção, `scrollWidth` e `clientWidth` foram ambos 320. Tabelas técnicas têm rolagem própria de 660 px, sem alargar a página.
- Aferição considera `documentElement.clientWidth`, não apenas `innerWidth`, pois este podia aumentar com conteúdo transbordante.
- Revisão independente de código/conteúdo concluída e correções integradas: alias com caminhos absolutos para Pretty URLs; menu móvel exposto no HTML até inicialização JS; migração de `#historia` e `#contactos`; comparação completa de arquivos reais/manifesto; validação de origem/porta antes do build e confirmação do deploy efetivamente publicado, sem sobrepor bloqueios.
- O resumo PED/W0 agora explicita fabricante de materiais, aços ferríticos/austeníticos e anexo ausente, preservando a condição de auditoria anual. Rótulos das 45 fontes localizados e descritor de endereço francês corrigido. Originais permanecem intactos.
- Sete regressões offline de `test_build.py` passaram: normalização/rejeição de origens, alias com caminhos absolutos, CTA inferior único, fallback móvel, SEO de produção e distinção entre deploy processado e realmente publicado com respostas simuladas. Nenhuma API foi chamada nesses testes.
- Migrações verificadas no navegador: `?lang=en#historia` para `/en/empresa/#historia`, `?lang=fr#contactos` para `/fr/contactos/#pedido-tecnico` e alias de certificado com ES/fragmento. Menu aprimorado abre, fecha por Escape sintetizado e devolve foco.
- Foi observado um `BrokenPipeError` local durante navegação que cancelou uma resposta. O preview passou a tratar somente desconexões do cliente, sem ocultar outras falhas; não foi falha de recurso do site.

### Destaque solicitado para certificados e categorias

- Aplicado tanto nas páginas antigas da porta 8630 quanto no build completo da porta 8631.
- Decisão final do utilizador: o botão **Consultar certificados fica somente mais abaixo, na seção Qualidade**. Foram retirados os botões do cabeçalho e a faixa extra do celular em ambas as versões. Continua laranja `#ffaf39`, com texto azul-escuro, 18 px / pelo menos 64 px no desktop e largura total no celular. O DOM confirmou um único botão de destaque na homepage e nenhum no cabeçalho.
- Categorias A empresa, Soluções, Capacidade e Qualidade: **22 px, peso 800 e blocos de 66 px** numa faixa própria de quatro colunas no desktop. Menu móvel: 22 px, peso 800 e pelo menos 64 px de área de toque.
- Teste dos cinco idiomas em 901 px sem corte de rótulos ou overflow; medidas de 22 px e 66 px confirmadas no DOM. Em 320 px, menu e botão laranja não alargaram a página; Escape sintetizado fechou e devolveu o foco.
- O acesso aos certificados foi exercitado e levou à biblioteca local correta. A faixa móvel de destaque foi posteriormente retirada por pedido do utilizador; links comuns de navegação continuam disponíveis. Recursos receberam controle de cache para o CSS/JS não ficar preso na versão anterior. As capturas com botão no topo abaixo são históricas e foram substituídas na versão final.
- [Estado final — categorias ampliadas, sem certificados no topo](previews/site-final-categorias-sem-certificados-no-topo.jpg)
- [Estado final — botão somente na seção inferior, desktop](previews/certificados-somente-embaixo-desktop.jpg)
- [Estado final — botão somente na seção inferior, celular](previews/certificados-somente-embaixo-mobile.jpg)
- [Histórico — categorias maiores, antes de retirar o botão do topo](previews/categorias-22px-site-completo.jpg)
- [Histórico — versão anterior com categorias maiores](previews/categorias-22px-versao-anterior.jpg)
- [Histórico — faixa móvel de certificados posteriormente retirada](previews/site-completo-certificados-destaque-mobile.jpg)

### Limites desta etapa

Sem deploy por falta de acesso configurado à hospedagem. Não há verificação de HTTPS, headers ou SEO de uma origem pública real, Search Console ou entrega de mensagens. Download é validado por destino/bytes/hashes; a gravação no disco do visitante não é inspecionável. Os testes não constituem auditoria de leitor de tela, teclado físico, Safari/Firefox ou dispositivos reais. A autorização declarada não valida certificados atuais ou cada frase técnica/traduzida.

## Histórico das versões anteriores

As seções seguintes documentam resultados anteriores à ampliação estática e não substituem o estado descrito acima.

## Ambiente

- Navegador integrado baseado em Chromium/Electron.
- Servidor estático Python, iniciado pela configuração de preview `arsopi-redesign`, porta 8630.
- Conteúdo verificado inicialmente em português e inglês; atualizações subsequentes exercitadas também em francês, espanhol e russo.
- Dimensões exercitadas: 320 × 720, 375 × 812, 768 × 1024, 901 × 900, 1024 × 900 e 1440 × 1000.
- O tamanho emulado foi restaurado para desktop ao terminar.

## Funcionalidades verificadas

| Fluxo | Resultado observado |
| --- | --- |
| Carregamento | Todas as oito imagens em uso carregaram; imagens distantes são carregadas sob demanda. Fonte local pronta. |
| Console, servidor e rede | Consultas sem erros de console, erros de servidor ou requisições com falha. |
| PT → EN → PT | Texto, títulos, rótulos, placeholders, alternativas das imagens, estado dos botões e separadores dos indicadores atualizaram. |
| Preservação dos campos no idioma | Trocar idioma preservou os dados introduzidos e traduziu o rascunho, sem traduzir o texto do visitante. |
| Quatro setores | Alimentar, Industrial, Fundição e Pós-venda abriram com textos e ilustração corretos em ambas as línguas. Repetidos após os ajustes finais. |
| Modais | Abertura em modo modal, foco inicial no fechamento, tentativa de foco externo bloqueada e retorno ao cartão após fechar confirmados. |
| Cancelamento de modal | Fechamento por botão e cancelamento nativo `requestClose()` confirmados. Não houve teste físico de Escape/Tab nos diálogos. |
| Setor → contacto | Escolha de Pós-venda preenchida no formulário; foco foi para o nome; fundo destravado após fechar. |
| Formulário vazio | Quatro campos obrigatórios identificados; mensagens localizadas; foco no primeiro erro. |
| Email inválido e espaços | Email malformado rejeitado; nome e mensagem compostos só por espaços rejeitados. |
| Rascunho válido | Pré-visualização gerada; assunto, destinatário e corpo do `mailto:` conferidos sem abrir a aplicação de email. |
| Caracteres especiais | Acentos, `&`, `+`, `?` e uma cadeia semelhante a HTML preservados como texto; não foi criado HTML executável no rascunho. |
| Empresa opcional e outra área | Campo opcional vazio e opção “Outra área” tratados corretamente. |
| Rascunho obsoleto | Alterar a mensagem ou o setor ocultou o rascunho antigo até nova preparação. |
| Privacidade do formulário | Não houve fetch/XHR nem navegação com os dados ao gerar o rascunho. Campos vazios após recarregar. |
| Copiar | O navegador integrado recusou a escrita na área de transferência. A mensagem de alternativa foi exibida e o texto do rascunho foi selecionado para cópia manual. A cópia automática não foi comprovada neste ambiente. |
| Menu móvel | Abre, atualiza `aria-expanded` e rótulo, fecha ao selecionar uma seção e responde a Escape sintetizado. Retorno de foco no Escape confirmado. |
| Mudança de breakpoint | Menu aberto em tablet fechou ao retornar a largura desktop. |
| Âncoras | Destinos de seção e posição abaixo do cabeçalho conferidos. |
| Destaque do menu | Seção em leitura recebe `aria-current`; ao voltar ao topo, nenhum item permanece destacado. |
| Aviso do conceito | Diálogo abriu com texto correto em inglês, foco no botão de fechar e sem transbordamento horizontal. |

## Visual e responsividade

- Capturas examinadas da abertura desktop, abertura tablet, abertura móvel, setores móveis, modal móvel, capacidade industrial, qualidade e formulário móvel.
- Nenhum transbordamento horizontal da página encontrado nas dimensões exercitadas, em PT e EN.
- Cabeçalho, cartões e formulário não apresentaram cortes de texto nas consultas realizadas. Títulos maiores em inglês quebram em mais linhas de forma prevista.
- Fonte Manrope local, tamanho do título, cores, fundos e espaçamentos confirmados por estilos computados, não só pelas capturas.
- Inputs móveis usam 16 px; largura do formulário e dos campos conferida em 375 px.
- Os recortes de produção foram refeitos nos limites entre as fotos originais, retirando a borda/fotografia vizinha. Textos alternativos ajustados em PT e EN para descrever maquinagem e corte a laser.

## Verificações estáticas

- Sem IDs duplicados; um `h1`; âncoras e arquivos locais existentes.
- Imagens com texto alternativo e traduções inglesas para todas as chaves do HTML.
- CSS analisado sem erros de sintaxe pelo parser disponível.
- Arquivos de imagem em uso com integridade verificada.
- Sem recursos remotos carregados automaticamente, analytics ou armazenamento de formulário.
- Links em novos separadores incluem `noopener noreferrer`.
- Contrastes principais de texto calculados. A fonte dos placeholders foi escurecida na primeira revisão.
- Botão de preparar rascunho fica desativado até o JavaScript inicializar, evitando submissão nativa sem o manipulador de demonstração.
- Regra de movimento reduzido presente no CSS; não foi realizada uma auditoria completa dessa preferência em todos os dispositivos.

## Evidências locais

- [Desktop](previews/desktop.jpg)
- [Tablet](previews/tablet.jpg)
- [Celular — abertura](previews/mobile.jpg)
- [Celular — setores](previews/mobile-setores.jpg)
- [Celular — formulário](previews/mobile-formulario.jpg)
- [Capacidade — fotos corrigidas](previews/capacidade.jpg)

## Atualização multilíngue — francês, espanhol e russo

### Implementação

- Cinco idiomas: português (`pt-PT`), inglês (`en-GB`), francês (`fr-FR`), espanhol (`es-ES`) e russo (`ru-RU`).
- Seletor nativo compacto com os nomes de cada língua; rótulo acessível traduzido.
- `translations.js` contém os três novos dicionários e os detalhes dos quatro setores. É carregado localmente antes de `script.js`, sem API externa.
- Tradução de toda a interface: página, menu móvel, atributos de acessibilidade, alternativas de imagens, avisos, rótulos e placeholders, validação, rascunhos e diálogo do conceito. Textos decorativos antes fixos também foram incluídos na tradução.
- `lang`, título e descrição da página atualizados; números formatados com `Intl.NumberFormat`; unidade de área russa em `м²`.
- Fonte Manrope verificada no arquivo: cobertura dos alfabetos russo, francês e espanhol, sem glifos ausentes nos conjuntos examinados. Carregamento dos caracteres cirílicos confirmado no preview.
- Campos preenchidos não são traduzidos nem perdidos na troca de idioma. A opção facultativa da empresa permanece localizada após várias trocas.

### Testes realizados

- Todos os cinco idiomas exercitados em 320, 375, 768, 901 e 1440 px, sem transbordamento horizontal da página. Cabeçalho sem sobreposição em 901 px.
- Os quatro setores abriram em cada idioma, com textos corretos, modalidade, foco inicial e retorno de foco. Os 12 diálogos FR/ES/RU também foram conferidos em 320 px, sem rolagem horizontal interna e com botão de fechar visível.
- Mensagens de campos vazios, email inválido, setor obrigatório e empresa opcional testadas nas cinco línguas.
- Rascunhos e destinos `mailto:` conferidos nos cinco idiomas, incluindo texto cirílico, acentos e caracteres especiais, sem envio. Texto semelhante a HTML permaneceu texto, sem elementos executáveis.
- Troca de idioma preservou os dados e traduziu o rascunho; alteração posterior de campo invalidou o rascunho antigo.
- Menu móvel aberto acompanhou a troca FR/ES/RU; rótulos de fechar e links atualizaram; Escape sintetizado fechou o menu e restaurou o foco.
- Diálogo do conceito conferido nas três novas línguas em celular, com textos corretos, foco e sem transbordamento.
- Comparação dos 166 elementos/atributos localizáveis com os dicionários FR/ES/RU sem divergências de conteúdo; os três dicionários têm 162 entradas cada.
- Sem requisições fetch/XHR geradas pelo formulário nem erros de console, servidor ou rede nas consultas finais.
- Formulário limpo antes da entrega. Nenhum envio de email ou contacto externo acionado.

### Capturas da atualização

- [Francês — desktop](previews/frances-desktop.jpg)
- [Espanhol — celular](previews/espanhol-mobile.jpg)
- [Russo — celular](previews/russo-mobile.jpg)

As capturas anteriores são registros da versão PT/EN antes do novo seletor. As novas capturas documentam a versão de cinco idiomas. As traduções não são versões oficiais nem passaram por revisão linguística profissional independente; a documentação do projeto permanece em português e os links oficiais conservam os destinos originais.

## Biblioteca local de certificados — versão anterior na homepage

Esta seção registra a primeira implementação, anterior à separação das páginas. Na versão atual, os cartões e o visualizador estão em `certificados.html`; os marcadores antigos conhecidos são migrados com JavaScript. As capturas desta seção são históricas.

### Conteúdo e proveniência

- Dez JPGs distintos obtidos da página oficial e guardados em `assets/certificados/`.
- As dez imagens foram lidas para identificar títulos, datas e condicionantes. Não foi presumida a atualidade a partir dos nomes de arquivo.
- Originais preservados sem alteração; hashes SHA-256 comparados aos registros em `origens.json`.
- Cópias APCER e IQNET mostram prazo em 19/12/2024; ASME U/U2/S em 31/07/2025; carta SGS em 23/05/2022. Apresentadas como cópias com prazo encerrado, não como prova da situação atual da empresa.
- Documentos TÜV indicam datas de 2027, sem atestado de vigência atual. National Board possui condição de autorização ASME válida; condição não verificada.
- SMETA descrito como carta de auditoria, não certificação ISO.
- Avisos, resumos e controles disponíveis em PT/EN/FR/ES/RU. As imagens mantêm a língua original e não foram traduzidas/adulteradas.

### Verificações funcionais

- Link da seção Qualidade leva a `#certificados` no próprio site; rodapé também inclui acesso à biblioteca.
- Dez cartões estáticos presentes no HTML, cada um com miniatura, Visualizar, Abrir arquivo, Baixar JPG e Link direto.
- Links de originais e download existentes independentemente do JavaScript, verificados estaticamente; desativação completa de JavaScript não foi exercitada no navegador.
- Dez originais abertos no visualizador, decodificados com as dimensões corretas e proporção preservada, sem recorte.
- Arquivos requisitados pelo navegador local: todos retornaram HTTP 200, `image/jpeg` e bytes com SHA-256 idêntico ao registro de origem.
- Abertura direta do JPG APCER confirmada como documento `image/jpeg` na mesma origem local, sem depender do site antigo.
- Botão de download acionado no visualizador sem sair da página; destino e nome de arquivo corretos. O destino salvo pelo gerenciador de downloads não ficou acessível à inspeção, portanto a persistência do arquivo no disco não foi comprovada.
- Ampliação para 1400 px e ajuste à largura funcionaram; a rolagem fica contida na área da imagem, sem gerar rolagem horizontal do diálogo ou da página.
- Modalidade, foco inicial, bloqueio de foco externo, retorno ao gatilho e fechamento por botão/cancelamento nativo `requestClose()` conferidos.
- Troca de idioma com documento aberto atualizou resumos, datas, avisos e controles, preservando o arquivo selecionado.
- Link direto `#certificado-asme-u` apontou ao cartão correspondente e ativou seu destaque visual.
- Bibliotecas e diálogos conferidos nos cinco idiomas em desktop e em 320 px. Tablet de 768 px com duas colunas, celular com uma coluna e desktop com três; sem transbordamento horizontal nos tamanhos exercitados.
- Console, servidor e rede consultados sem erros nas verificações finais.

### Links de desenvolvimento

- Biblioteca local: `http://localhost:8630/#certificados`
- Cartão de exemplo: `http://localhost:8630/#certificado-asme-u`
- Original de exemplo: `http://localhost:8630/assets/certificados/asme_u_2016.jpg`

São links locais. Nenhum domínio, hospedagem ou endereço público foi criado. Os caminhos relativos podem ser reutilizados numa hospedagem futura, sujeita às permissões de publicação.

### Capturas

- [Biblioteca — desktop](previews/certificados-desktop.jpg)
- [Biblioteca — celular](previews/certificados-mobile.jpg)
- [Documento — visualizador móvel](previews/certificado-visualizador-mobile.jpg)

Os documentos são digitalizações com resumos editoriais, não transcrições integrais acessíveis. A biblioteca não autentica assinaturas, não consulta suspensão/revogação e não valida a certificação atual junto aos emissores.

## Página exclusiva e botões ampliados — versão atual

### Estrutura, navegação e textos

- `index.html` mantém a apresentação institucional e uma seção Qualidade concisa, com acesso à biblioteca. Os dez cartões e o visualizador foram transferidos para `certificados.html`, sem duplicação oculta na homepage.
- A página exclusiva tem H1, título, descrição, breadcrumb, menu e rodapé próprios; oferece retorno à homepage e à seção de contactos. O formulário e os detalhes dos setores permanecem apenas na homepage.
- O JavaScript partilhado inicializa somente os componentes presentes. Não foram observados erros por ausência do formulário, dos indicadores ou de diálogos da outra página.
- Textos da seção Qualidade, apresentação, resumos técnicos, avisos e controles revistos em PT/EN/FR/ES/RU. Os cinco dicionários documentais têm 60 chaves cada, com o mesmo conjunto de chaves.
- A redação distingue claramente documentos disponíveis, prazos impressos e vigência não confirmada. Datas, escopos, assinaturas e conteúdo das imagens não foram alterados.
- Links entre páginas preservam o idioma pelo parâmetro validado `?lang=fr`, por exemplo, sem cookies nem armazenamento. Navegação nos dois sentidos e metadados próprios conferidos; parâmetro desconhecido, incluindo `__proto__`, usa português.
- Marcadores antigos conhecidos migram para a nova página com JavaScript: `/?lang=es#certificado-asme-u` tornou-se `/certificados.html?lang=es#certificado-asme-u`; `/?lang=fr#certificados` preservou francês na página exclusiva.
- Links relativos continuam adequados à estrutura estática. Os links básicos de página, originais e downloads estão no HTML; não foi exercitada uma sessão completa com JavaScript desativado.

### Botões e responsividade

- Botões principais com altura mínima de 56 px no desktop e 54 px no celular; texto de 14 px e espaçamento ampliado. Rótulos longos podem aumentar a altura, sem corte forçado.
- Ações de cada documento com pelo menos 48 px no desktop. No celular, Visualizar e Descarregar JPG ficam em linhas separadas, cada uma com 50 px; em 375 px, mediram 293 × 50 px na primeira ficha.
- Controles do visualizador com pelo menos 48 px; menu e fechamento com 44 × 44 px; links auxiliares com área mínima de interação de 44 px de altura.
- Página exclusiva exercitada nos cinco idiomas, incluindo larguras de 320, 375, 768, 901 e 1440 px ao longo da revisão. Sem transbordamento horizontal nas verificações; cabeçalho sem sobreposição e ações sem corte de texto nos testes de 901 e 1440 px.
- Visualizador móvel em 320 px conferido nos cinco idiomas, com zoom contido, fechamento visível e sem transbordamento do diálogo ou da página.
- Viewport emulado restaurado para desktop ao terminar.

### Documentos e regressões

- Os dez documentos foram abertos em cada um dos cinco idiomas: 50 exercícios de visualização, verificando arquivo, dimensões, descrição localizada, modalidade, download e retorno de foco.
- Os dez JPGs requisitados no navegador local retornaram HTTP 200; bytes e hashes SHA-256 coincidiram com `origens.json`. A verificação local dos arquivos também confirmou integridade e tamanhos.
- Ampliação, ajuste à largura, fechamento por botão e cancelamento nativo `requestClose()` mantidos. O destino e o nome do download foram conferidos; a gravação pelo gerenciador de downloads no disco não ficou disponível à inspeção.
- Quatro detalhes dos setores da homepage reabertos após a separação das páginas, com foco e fechamento preservados. Ação principal do diálogo com 56 px e fechamento com 44 px.
- Formulário vazio exibiu quatro erros e focou o nome. Um rascunho válido em espanhol foi gerado sem envio; a troca para russo preservou os dados e traduziu a interface do rascunho. Nenhuma aplicação de email foi aberta.
- Menu móvel conferido com abertura, ações de navegação e Escape sintetizado, incluindo retorno de foco. Não equivale a um teste com teclado físico ou leitor de tela.
- Verificação estática das duas páginas: um H1 por página, IDs únicos, destinos locais e referências ARIA existentes, imagens com texto alternativo, scripts/estilos presentes e grafia `viewBox` preservada. Um fechamento HTML inválido de `br` no aviso do conceito foi corrigido.
- Consultas finais de console, rede e servidor sem erros ou requisições com falha.

### Endereços atuais de desenvolvimento

- Página exclusiva: `http://localhost:8630/certificados.html`
- Exemplo em francês: `http://localhost:8630/certificados.html?lang=fr`
- Link individual: `http://localhost:8630/certificados.html#certificado-asme-u`
- Original: `http://localhost:8630/assets/certificados/asme_u_2016.jpg`

Estes endereços funcionam somente com o servidor local ativo; não são links públicos. Os endereços `/#certificados` da seção histórica acima foram substituídos pela página exclusiva.

### Evidências desta versão

- [Página de certificados — desktop](previews/pagina-certificados-desktop.jpg)
- [Documentos e botões — desktop](previews/documentos-botoes-desktop.jpg)
- [Página de certificados — celular](previews/pagina-certificados-mobile.jpg)
- [Ações ampliadas dos documentos — celular](previews/documentos-botoes-mobile.jpg)

As capturas antigas foram preservadas como histórico. O pacote atualizado inclui as duas páginas, recursos locais, dez documentos originais, miniaturas, traduções, documentação e capturas.

## Limites

Esta verificação cobre o navegador integrado e tamanhos emulados, não uma matriz física de dispositivos nem testes independentes em Safari/Firefox. Não substitui auditoria completa de acessibilidade com leitor de tela e teclado real.

O formulário permanece demonstrativo, sem backend. Não foram acionados envio de email, telefone ou links externos reais. A validade atual de certificados e os direitos de publicação das imagens continuam dependendo de confirmação com os titulares.
