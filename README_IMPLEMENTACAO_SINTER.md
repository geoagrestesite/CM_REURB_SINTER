# CM REURB — preparação para Cadastro Imobiliário Geral e SINTER

## Identificação municipal
- Município: São Sebastião do Passé/BA
- Código IBGE: **2929503** (confirmado na página oficial do IBGE)

## O que foi acrescentado
- Campos SINTER na tabela `cadastros_reurb`, mantendo os campos existentes.
- Tabelas `sinter_titulares`, `sinter_envios` e `sinter_configuracoes`.
- Rotas autenticadas para status, diagnóstico, complementação, titulares, prévia de payload, histórico e transmissão protegida.
- Tela “Cadastro Imobiliário / SINTER” acessível no menu Mais.
- Expansão da inscrição imobiliária para 45 caracteres.
- Migração compatível via `ALTER TABLE ... ADD COLUMN IF NOT EXISTS` e `db.create_all()` no endpoint `/setup`.

## Limite técnico importante
Este pacote prepara o sistema e implementa o fluxo de integração, mas **não significa que a Prefeitura já esteja habilitada nem que a API esteja homologada**. O manual de API disponível no portal está em evolução e os endpoints/domínios precisam ser conferidos no Swagger vigente do ambiente de testes antes de liberar transmissão. Por segurança, `SINTER_TRANSMISSION_ENABLED` é `false` por padrão. A tela permite diagnóstico, complementação e prévia; a transmissão real fica bloqueada até a Prefeitura formalizar convênio, credenciar transmissores e configurar endpoint/token corretos.

## Variáveis de ambiente (Render)
Ver `ENV_RENDER_EXEMPLO.txt`. Com as credenciais em mãos: preencha `SINTER_CLIENT_ID` e `SINTER_CLIENT_SECRET`, mantenha `SINTER_AMBIENTE=TESTES` e mude `SINTER_TRANSMISSION_ENABLED` para `true`. `SINTER_API_URL` e `SINTER_API_TOKEN` não são mais usadas.

A alteração (PUT) não envia `DadosGeo`; pela documentação, isso remove vínculos de lotes geográficos existentes no SINTER. Se o município usar esses vínculos, inclua-os antes de alterar.

## Implantação cuidadosa
1. Faça backup do PostgreSQL/Neon e dos arquivos atuais.
2. Substitua o backend atual pelo `app.py` deste pacote e publique o `index.html` no local servido pelo frontend.
3. Mantenha `SINTER_TRANSMISSION_ENABLED=false`.
4. Execute `/setup` uma única vez em janela controlada para criar as tabelas novas e colunas ausentes.
5. Faça login e abra Mais → Cadastro Imobiliário / SINTER.
6. Verifique o painel e rode diagnóstico; valide em ambiente de teste depois da Prefeitura liberar o acesso.
7. Só habilite produção após validação formal e conferência do payload com o Swagger atual.

## Endpoints incluídos
- `GET /api/sinter/status`
- `GET /api/sinter/diagnostico`
- `GET|PUT /api/sinter/cadastro/<id>`
- `POST|DELETE /api/sinter/titulares/...`
- `GET /api/sinter/payload/<id>`
- `GET /api/sinter/historico`
- `POST /api/sinter/transmitir/<id>` (fail-closed; exige admin + flag + token + URL)

## Pontos que exigem decisão/validação municipal
- Qual é a chave oficial da unidade: inscrição imobiliária existente, nova inscrição, ou outra composição.
- Quais cadastros da base são unidades imobiliárias individualizadas, especialmente casos de lote com múltiplas edificações/unidades.
- Domínios oficiais de tipo de imóvel, tipo arquitetônico, destinação e tipo de logradouro.
- Titularidade e dados de registro: inserir apenas após confirmação documental.
- Campos do payload e URL atuais: confirmar no Swagger do ambiente de testes.

## Importante sobre CIB
CIB emitido em ambiente de testes é experimental e não pode ser usado como CIB oficial. Só internalize CIB gerado em produção após confirmação da resposta oficial.
