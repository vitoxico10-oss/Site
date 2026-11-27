# Arsopi — site institucional multilíngue

## Estado e decisões

A versão atual amplia o estudo inicial para um site institucional completo com conteúdo técnico e SEO. O utilizador confirmou nesta etapa autorização para usar a marca, as imagens e os documentos, escolheu hospedagem gratuita e manteve o formulário como demonstração local, **sem envio de pedidos**.

O site está implementado localmente. **Nenhum deploy público foi realizado:** não há acesso a uma conta/projeto de hospedagem configurado nesta sessão. O domínio `arsopi.pt` não foi alterado. Não foram enviados emails, formulários ou contactos externos reais.

## Conteúdo incluído

**16 páginas de conteúdo em cinco idiomas**, com mapa do site e página de erro traduzidos: 90 páginas localizadas geradas (18 por idioma), além de entradas de compatibilidade.

- Página inicial e empresa/história/grupo.
- Alimentar, lacticínios e limpeza CIP.
- Equipamentos industriais e aplicações.
- Fundição, recursos, famílias de materiais e documentação.
- Engenharia/capacidade e materiais/referenciais/ferramentas.
- Qualidade, certificados e documentação técnica.
- Pós-venda e contactos com preparação local de briefing.
- Transparência, referências publicadas, recrutamento e projetos financiados.
- Privacidade e utilização da implementação real.

PT, EN, FR, ES e RU têm **HTML próprio já traduzido**, acessível sem JavaScript. As ligações de idioma apontam para páginas equivalentes. Não é necessária uma API de tradução, Node, npm, framework, CMS ou base de dados.

O menu principal foi ampliado a pedido do utilizador: **22 px, peso 800 e blocos de 66 px** numa faixa própria no desktop. No menu móvel, 22 px e pelo menos 64 px de altura. Por decisão posterior, **Consultar certificados fica somente mais abaixo, na seção Qualidade**, como botão laranja ampliado; não existe botão de certificados no cabeçalho nem faixa extra no celular. Links comuns de documentação permanecem na navegação/rodapé. Os mesmos ajustes foram aplicados às páginas antigas da porta 8630.

## Fontes e precisão

Pesquisa e revisão crítica em [PESQUISA-CONTEUDO.md](PESQUISA-CONTEUDO.md). Créditos/proveniência em [FONTES.md](FONTES.md).

- A área de 141.500 m² e números divergentes de colaboradores não são utilizados como destaque atual.
- Capacidades de equipamento, máquina, forno e ensaio são distinguidas, sem combinar máximos independentes.
- Referenciais, ferramentas e autorizações não são tratados como categorias equivalentes.
- Lacticínios tem âmbito integrado documentado; isso não é extrapolado para toda a oferta.
- Metas de financiamento não são apresentadas como resultados alcançados.
- Não há faturação, clientes, testemunhos, preços, SLA ou casos inventados.

## Documentos locais

- Dez JPGs originais de certificados/autorizações/carta de auditoria, com miniaturas, datas, metadados, filtros, visualização ampliável, original e download.
- Um PDF histórico de três páginas de materiais da fundição. Três URLs de origem devolviam o mesmo arquivo, portanto não são apresentados como três documentos distintos.
- Integridade SHA-256 dos JPGs em `assets/certificados/origens.json`; PDF em `assets/documentos/origens.json`.

**Cópia não é certificação atual.** APCER/IQNET e ASME/SGS têm prazos impressos encerrados. TÜV possui datas/condições a confirmar; National Board depende de autorização ASME válida. As imagens não foram traduzidas, adulteradas ou recriadas. Os resumos não são transcrições integrais acessíveis nem validação junto dos emissores.

## Formulário: preparação, não envio

O formulário gera um briefing local de Alimentar, Industrial, Fundição, Pós-venda ou outra área. Possui validação, orientação técnica e campos opcionais. O texto pode ser copiado, mas não é recebido pela Arsopi nem enviado pelo site.

Sem backend, upload de anexos, armazenamento local de dados ou submissão nativa. O botão fica desativado no HTML até o JavaScript inicializar. Conteúdo do visitante usa `textContent`, não HTML. Alterar campos invalida o rascunho anterior. Ao sair/recarregar não há persistência. Links de telefone/email são independentes e só abrem por ação do visitante.

## Estrutura

```text
content/pt.json … ru.json    Conteúdo e UI de cada idioma
content/sources.json        Identificadores e URLs de origem
build.py                    Gerador estático comum
site.js                     Menu, documentos, filtros e briefing
site.css                    Estilos da ampliação
styles.css                  Base visual original reutilizada
certificates.js             Catálogo e resumos documentais
site.config.json            Modo e URL-base, sem segredos
verify.py                   Verificações estáticas completas
test_build.py               Regressões offline de geração e implantação
preview_server.py           Preview com headers e 404 real
deploy.py                   Preparação/implantação autorizada
public/                     SOMENTE a saída pública gerada
build-manifest.json         Lista/hashes de arquivos públicos
assets/                     Recursos locais e proveniência
research/                   Pesquisa interna — não publicar
PUBLICACAO.md               Acesso, implantação e recuperação
VERIFICACAO.md              Resultados e limitações dos testes
previews/                   Evidências — não publicar
```

Os antigos `index.html`, `certificados.html`, `script.js` e `translations.js` na raiz preservam a versão anterior para referência. **A versão atual é `public/`, não esses arquivos antigos.** Não publicar a raiz do projeto.

## Gerar e validar

Requisito de geração: Python 3, biblioteca padrão. A verificação usa BeautifulSoup e tinycss2, já disponíveis neste ambiente; veja `requirements-dev.txt`. O site publicado não tem dependências de runtime.

```bash
python3 build.py
```

```bash
python3 verify.py
```

```bash
python3 test_build.py
```

O padrão é preview sem URL pública, com `noindex` e sitemap vazio em vez de endereços fictícios. O build de produção exige uma origem HTTPS real autorizada, fornecida por argumento ou configuração. Cada tradução usa canonical próprio e `hreflang` recíproco. Nenhum ranking ou indexação é garantido.

## Preview

A configuração **`arsopi-completo`** usa a ferramenta de preview na porta **8631**, servindo somente `public/` e aplicando os headers de segurança locais. A configuração antiga na porta 8630 continua sendo a versão anterior.

Endereços locais da versão atual:

- `http://localhost:8631/pt/`
- `http://localhost:8631/pt/alimentar/`
- `http://localhost:8631/pt/engenharia/`
- `http://localhost:8631/pt/certificados/`
- `http://localhost:8631/fr/certificados/`
- `http://localhost:8631/pt/contactos/`

Fora do preview integrado:

```bash
python3 preview_server.py
```

O servidor faz bind apenas em 127.0.0.1. Para terminar, use Ctrl+C. Links locais não são compartilháveis pela internet.

## SEO e publicação

Leia [PUBLICACAO.md](PUBLICACAO.md). O pacote público é produzido por allowlist e exclui fontes, pesquisa, capturas, ZIPs e segredos. Estão preparados headers, CSP, 404, mapa, metadados sociais e dados estruturados factuais. Preview continua `noindex`; canonical, hreflang e sitemap públicos dependem do domínio real.

```bash
python3 deploy.py --prepare
```

Esse comando não publica. A publicação autenticada exige projeto existente da conta do utilizador e acesso seguro fora do chat. Não cole tokens ou senhas em mensagens. Conta, plano gratuito, limites vigentes e serviços devem ser confirmados na plataforma. Não foi comprado domínio nem contratado serviço pago.

## Limites

As traduções e a redação são adaptações técnicas com fontes, não uma garantia de revisão jurídica, linguística ou de engenharia profissional. Datas/condições dos documentos devem ser atualizadas pelo responsável. O alojamento pode tratar logs técnicos, mesmo sem analytics no código. Não foram configurados Search Console, monitorização contínua, CMS, backend ou entregas de email.
