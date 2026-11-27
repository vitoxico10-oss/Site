# Publicação — acesso e operação

## Estado atual

O utilizador confirmou autorização para marca, imagens e documentos, escolheu hospedagem gratuita e manteve o formulário sem envio. O projeto foi preparado para implantação na Netlify; **não existe conta/projeto autenticado nesta sessão e nenhum deploy foi realizado**. O domínio oficial `arsopi.pt` não foi alterado.

A pasta `public/` é a saída correta. Não publique a raiz do projeto: ela contém pesquisa, código de geração, evidências e arquivos de trabalho. O pacote `arsopi-publicacao.zip` inclui somente a lista pública definida no manifesto.

## Caminho recomendado: projeto gratuito da sua conta

1. Entre na sua própria conta Netlify, usando o plano gratuito disponível na plataforma. Revise os limites e condições vigentes; gratuito não significa tráfego ou recursos ilimitados.
2. Crie um projeto estático vazio ou por implantação manual. Não altere projetos existentes sem backup e autorização específica.
3. A plataforma atribui um endereço HTTPS `netlify.app`. Esse endereço real deve ser informado como URL-base do build antes de ativar indexação.
4. O build de pré-publicação usa `noindex`. Pode servir para conferência online, mas não é protegido por senha e não deve conter informação confidencial. Não confunda `noindex` com acesso privado.
5. Gere a versão de produção com o endereço real, confira os testes e implante apenas a pasta `public/` ou o ZIP de publicação.

## Preparar sem publicar

A partir da pasta do projeto:

```bash
python3 deploy.py --prepare
```

Gera e valida o build de preview e o ZIP, sem enviar nada. Sem URL final, o sitemap não contém URLs fictícias e a indexação fica desativada.

Para o build indexável, configure `base_url` em `site.config.json` com a origem HTTPS real do projeto e `mode` como `production`, ou utilize os argumentos documentados no próprio script. Não use `arsopi.pt` como canonical se este conteúdo estiver hospedado apenas num endereço temporário distinto.

## Publicação automatizada opcional

O script `deploy.py --publish` só atua sobre **um projeto existente**, identificado por `NETLIFY_SITE_ID`, e exige `NETLIFY_AUTH_TOKEN` no ambiente. Não cria contas, projetos pagos ou domínios. Configure esses valores fora da conversa e nunca os escreva no código, JSON de configuração público, histórico de comandos compartilhado ou ZIP. Não cole senhas ou tokens no chat.

```bash
python3 deploy.py --publish
```

Antes do upload, o script verifica a origem HTTPS completa da conta/projeto selecionado, rejeita portas inválidas/não convencionais, gera o build e executa as verificações. Após o processamento, relê o projeto e exige que `published_deploy.id` corresponda ao novo deploy; bloqueios de publicação não são removidos automaticamente. Um deploy publicado ainda precisa de conferência do site público. O retorno de `state: ready` não comprova publicação, indexação, ranking, receção de emails nem conformidade jurídica.

## SEO antes e depois do endereço final

Preparado: HTML traduzido por idioma, títulos, descrições, hierarquia, ligações, imagem social, dados estruturados factuais, canonical próprio, `hreflang` recíproco e sitemap gerados a partir da mesma configuração.

Ainda dependem do destino real: URLs absolutas de produção, verificação pública, propriedade Search Console e submissão do sitemap. Nada foi enviado ao Search Console. Publicar num novo domínio não migra automaticamente autoridade, URLs ou resultados do portal antigo; redirecionamentos em `arsopi.pt` exigem acesso e plano próprios.

## Conferência pública obrigatória

- HTTPS ativo e endereço preferido correto.
- Página inicial e páginas traduzidas com HTTP 200; página inexistente com HTTP 404 real.
- CSS, fontes, imagens, dez JPGs e PDF carregados.
- Canonical e `hreflang` no domínio correto; sitemap apenas com páginas indexáveis.
- Preview sem indexação; produção aprovada sem `noindex` acidental nas páginas de conteúdo.
- Headers `_headers` aplicados pelo provedor, sem violações CSP do próprio código.
- Navegação e idioma com links reais; formulário identificado como preparação local sem envio.
- Nenhuma pesquisa interna, segredo, ZIP de trabalho ou captura publicada.

## Recuperação e manutenção

Mantenha o ZIP anterior e o identificador do deploy publicado antes de substituir um site. A Netlify oferece histórico de deploys para restaurar uma versão anterior; a ação de rollback deve ser realizada na conta autorizada. O script regista o identificador anterior quando disponível, mas não faz rollback automático.

Estabeleça responsáveis para renovar/verificar documentos, rever contactos, aprovar texto técnico e traduções e acompanhar disponibilidade/limites de hospedagem. Não foram configurados monitorização contínua, analytics, CMS, backend, envios ou anexos.

## Documentação consultada

- API e autenticação: https://docs.netlify.com/api-and-cli-guides/api-guides/get-started-with-api/
- HTTPS: https://docs.netlify.com/manage/domains/secure-domains-with-https/https-ssl/
- Headers: https://docs.netlify.com/manage/routing/headers/
- Google, versões multilíngues: https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites
- Google, versões localizadas: https://developers.google.com/search/docs/specialty/international/localized-versions
- Google, noindex: https://developers.google.com/search/docs/crawling-indexing/block-indexing
