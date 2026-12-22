"""Cliente da API SINTER (Unidades Imobiliárias).
Referência: https://docs.receitafederal.gov.br/sinter/literal/ (consultada em 22/12/2026).
Só precisa de SINTER_CLIENT_ID e SINTER_CLIENT_SECRET no ambiente do servidor."""
import json
import os
import urllib.error
import urllib.parse
import urllib.request

URLS = {
    'TESTES': 'https://api.receitafederal.gov.br/prr-sinter',
    'PRODUCAO': 'https://api.sinter.receitafederal.gov.br',
}


class SinterErro(Exception):
    def __init__(self, mensagem, status=None, corpo=None):
        super().__init__(mensagem)
        self.status, self.corpo = status, corpo


def ambiente():
    valor = os.environ.get('SINTER_AMBIENTE', 'TESTES').strip().upper()
    if valor not in URLS:
        raise SinterErro('SINTER_AMBIENTE deve ser TESTES ou PRODUCAO.')
    return valor


def url_base():
    return (os.environ.get('SINTER_BASE_URL', '').strip() or URLS[ambiente()]).rstrip('/')


def configurado():
    return bool(os.environ.get('SINTER_CLIENT_ID') and os.environ.get('SINTER_CLIENT_SECRET'))


def _http(metodo, url, dados=None, cabecalhos=None):
    req = urllib.request.Request(url, data=dados, method=metodo,
                                 headers={'Accept': 'application/json', **(cabecalhos or {})})
    try:
        with urllib.request.urlopen(req, timeout=35) as resp:
            status, corpo = resp.status, resp.read().decode('utf-8', 'replace')
    except urllib.error.HTTPError as e:
        corpo = e.read().decode('utf-8', 'replace')
        raise SinterErro(f'SINTER respondeu HTTP {e.code}: {corpo[:1500]}', e.code, corpo)
    except OSError as e:
        raise SinterErro(f'Sem comunicação com o SINTER: {e}')
    try:
        return status, json.loads(corpo) if corpo else {}
    except ValueError:
        raise SinterErro('Resposta do SINTER não é JSON.', status, corpo)


def obter_token():
    """O token dura cerca de 60 segundos, por isso é pedido a cada operação."""
    if not configurado():
        raise SinterErro('SINTER_CLIENT_ID e SINTER_CLIENT_SECRET não configurados.')
    form = urllib.parse.urlencode({
        'grant_type': 'client_credentials',
        'client_id': os.environ['SINTER_CLIENT_ID'].strip(),
        'client_secret': os.environ['SINTER_CLIENT_SECRET'].strip(),
    }).encode()
    _, obj = _http('POST', url_base() + '/v1/keycloak/oidc/token', form,
                   {'Content-Type': 'application/x-www-form-urlencoded'})
    if not obj.get('access_token'):
        raise SinterErro('O SINTER não devolveu access_token.')
    return obj['access_token']


def _chamar(metodo, caminho, payload=None):
    cab = {'Authorization': 'Bearer ' + obter_token()}
    dados = None
    if payload is not None:
        dados = json.dumps(payload, ensure_ascii=False, separators=(',', ':')).encode('utf-8')
        cab['Content-Type'] = 'application/json'
    return _http(metodo, url_base() + caminho, dados, cab)


def incluir(ibge, payload):
    return _chamar('POST', f'/api/v1/{ibge}/ui', payload)


def alterar(ibge, cib, payload):
    return _chamar('PUT', f'/api/v1/{ibge}/ui/{urllib.parse.quote(cib, safe="")}', payload)


def consultar(ibge, inscricao):
    return _chamar('GET', f'/api/v1/{ibge}/ui/{urllib.parse.quote(inscricao, safe="")}')


def extrair_cib(resposta):
    for chave in ('uiIncluida', 'uiAlterada'):
        cib = ((resposta.get(chave) or {}).get('cib') or {}).get('valor')
        if cib:
            return cib
    return (resposta.get('Cib') or {}).get('valor')  # formato da consulta
