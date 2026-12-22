# Checklist de implantação — CM REURB / SINTER

- [ ] Backup validado do banco PostgreSQL/Neon e dos arquivos atuais.
- [ ] Conferir URL e banco do backend atual antes de substituir o serviço.
- [ ] Preservar todas as variáveis de ambiente já usadas pelo backend (DATABASE_URL, SECRET_KEY e demais).
- [ ] Publicar `app.py` como backend e `index.html` no frontend correto.
- [ ] Manter `SINTER_TRANSMISSION_ENABLED=false`.
- [ ] Executar `/setup` em janela controlada para criar tabelas e colunas.
- [ ] Conferir login, cadastro, edição, mapas/QGIS, construções, IPTU, documentos, importação e exportação.
- [ ] Abrir Mais → Cadastro Imobiliário / SINTER.
- [ ] Verificar diagnóstico sem transmitir.
- [ ] Confirmar formalmente o convênio e os perfis com a Prefeitura.
- [ ] Obter acesso aos ambientes de teste e produção e tokens específicos.
- [ ] Conferir o Swagger atual e ajustar endpoint, autenticação, enumerações e contrato JSON.
- [ ] Executar testes controlados no ambiente TESTES; descartar CIBs de teste.
- [ ] Validar resultados com a equipe municipal responsável.
- [ ] Somente então habilitar produção e internalizar CIBs oficiais.

**Não marque a publicação como concluída apenas porque o backend compila.** É necessária validação funcional no ambiente real, com banco de homologação/testes e aprovação municipal.
