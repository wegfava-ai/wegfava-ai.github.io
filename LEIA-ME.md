# Memorial v10
Abra index.html. A base publicacoes.json contém os 81 registros existentes.
Execute `python sincronizar.py` em um computador com internet e Python 3. Opcionalmente configure ORCID_TOKEN (read-public) e OPENALEX_API_KEY como variáveis de ambiente; não publique credenciais. O script gera relatorio-integracao.json sem alterar a base original. Abra o relatório na página Fontes de dados. Correspondências por DOI são exatas; registros sem correspondência exigem revisão manual. Crossref verifica resolução, não autoria ou correção integral. Nenhuma tarefa periódica está ativada.

# Versão 10 — publicação
1. Extraia o ZIP e abra index.html. Para publicar, envie os arquivos estáticos à raiz de uma hospedagem HTTPS (GitHub Pages ou equivalente). Os scripts Python e relatórios privados podem ficar fora da pasta pública.
2. Após definir o endereço real, execute `python configurar_dominio.py https://SEU-DOMINIO` na pasta do projeto, substituindo pelo endereço definitivo (inclua o subdiretório se houver). O comando gera sitemap.xml, URLs canônicas e a referência no robots.txt. Não execute com um endereço fictício.
3. Publique os arquivos resultantes e verifique as páginas PT/EN, o menu móvel, a fotografia, a busca e os filtros. Envie o sitemap ao Google Search Console quando o domínio estiver validado.
4. Para atualizar a bibliografia, execute sincronizar.py e revise o relatório. O catálogo HTML não é regenerado automaticamente a partir do JSON: mantenha as duas versões HTML coerentes após aprovar alterações.

Verificação local: 81 registros JSON preservados; links, âncoras e recursos locais conferidos estaticamente nas nove páginas. O navegador automatizado foi bloqueado pelo ambiente (ERR_BLOCKED_BY_ADMINISTRATOR); testes funcionais e visuais ainda necessários. DOI e indicadores não foram revalidados. Nenhum domínio foi registrado nem hospedagem ativada.
