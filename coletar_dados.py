"""Baixa os dados das cartas e gera data/monstros.csv e data/cartas.csv.
Downloads the card data and creates data/monstros.csv and data/cartas.csv.

Fonte / Source: YGOJSON (https://github.com/iconmaster5326/YGOJSON)
Uso / Usage: python coletar_dados.py
"""
import csv
import json
import urllib.request

BASE = 'https://raw.githubusercontent.com/iconmaster5326/YGOJSON/v1/aggregate/'
EXTRA_DECK = ['fusion', 'synchro', 'xyz', 'link']


def baixar(nome):
    print('Baixando / Downloading', nome)
    with urllib.request.urlopen(BASE + nome) as resposta:
        return json.load(resposta)


def primeiras_datas(colecoes):
    """Data mais antiga em que cada carta apareceu, em qualquer país."""
    datas = {}
    for colecao in colecoes:
        paises = colecao.get('locales', {})
        for conteudo in colecao['contents']:
            # Só cartas físicas: ignora Duel Links e Master Duel
            if not {'ocg', 'tcg'} & set(conteudo.get('formats', [])):
                continue
            for pais in conteudo.get('locales') or paises:
                data = paises.get(pais, {}).get('date')
                if not data:
                    continue
                for item in conteudo.get('cards', []):
                    carta = item['card']
                    datas[carta] = min(data, datas.get(carta, data))
    return datas


def salvar_cartas(cartas, datas, series):
    """Todas as cartas (monstros, magias e armadilhas) com seus arquétipos."""
    nomes = {s['id']: s['name'].get('en', '') for s in series if s['archetype']}
    with open('data/cartas.csv', 'w', newline='', encoding='utf-8') as arquivo:
        saida = csv.writer(arquivo)
        saida.writerow(['nome', 'carta', 'lancamento', 'tamanho_texto', 'arquetipos'])
        for c in cartas:
            if c['cardType'] not in ('monster', 'spell', 'trap') or c.get('illegal'):
                continue
            texto = c['text'].get('en', {})
            # Monstro sem efeito só tem texto de história, então conta como 0
            tem_texto = c['cardType'] != 'monster' or 'effect' in c.get('classifications', [])
            palavras = len((texto.get('effect') or '').split()) if tem_texto else 0
            arquetipos = sorted({nomes[i] for i in c.get('series', []) if nomes.get(i)})
            saida.writerow([texto.get('name', ''), c['cardType'], datas.get(c['id'], ''),
                            palavras, ';'.join(arquetipos)])


def main():
    cartas = baixar('cards.json')
    datas = primeiras_datas(baixar('sets.json'))
    salvar_cartas(cartas, datas, baixar('series.json'))
    with open('data/monstros.csv', 'w', newline='', encoding='utf-8') as arquivo:
        saida = csv.writer(arquivo)
        saida.writerow(['nome', 'lancamento', 'ataque', 'defesa', 'nivel', 'tipo',
                        'atributo', 'categoria', 'pendulo', 'tem_efeito', 'tamanho_texto'])
        for c in cartas:
            if c['cardType'] != 'monster' or c.get('illegal'):
                continue
            texto = c['text'].get('en', {})
            tipos = c.get('monsterCardTypes', [])
            categoria = next((t for t in EXTRA_DECK if t in tipos),
                             'ritual' if 'ritual' in tipos else 'main')
            efeito = 'effect' in c.get('classifications', [])
            # Guarda só a quantidade de palavras do efeito, não o texto da carta
            palavras = len((texto.get('effect') or '').split()) if efeito else 0
            saida.writerow([texto.get('name', ''), datas.get(c['id'], ''), c.get('atk', ''),
                            c.get('def', ''), c.get('level', ''), c.get('type', ''),
                            c.get('attribute', ''), categoria, int('pendulum' in c.get('classifications', [])),
                            int(efeito), palavras])
    print('Pronto / Done: data/monstros.csv, data/cartas.csv')


if __name__ == '__main__':
    main()
