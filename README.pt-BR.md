# ARA 1438 — Nebula Catalog

[English](README.md) · [Español](README.es.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Catálogo de nebulosas e objetos de céu profundo, pontuado para a abertura do seu telescópio.

A interface web é totalmente trilíngue (EN padrão, PT, ES), com seletor visível e preferência salva.

## O que faz

- Catálogo embutido de 12 nebulosas (emissão, planetária, reflexão, escura, remanescente de supernova) com magnitude, tamanho angular e distância.
- Pontuação de visibilidade 0–100 a partir da magnitude integrada, do brilho de superfície médio e da magnitude limite do telescópio para a sua abertura.
- Interface de cartões-nuvem de gás com filtros de magnitude/abertura/tipo; o CLI `catalog` recebe uma consulta JSON.

![print](assets/print.png)

## Demo (determinística, offline)

```console
$ ./bin/ara1438 demo
Nebula Catalog — demo (2026-12-18)
  M45 Pleiades nebulosity      mag 1.6  visibility 95/100  444 ly
  M16 Eagle Nebula             mag 6.4  visibility 74/100  7000 ly
  M42 Orion Nebula             mag 4.0  visibility 72/100  1344 ly
  NGC 7000 North America       mag 4.0  visibility 69/100  2590 ly
  M27 Dumbbell Nebula          mag 7.5  visibility 61/100  1360 ly
  M17 Omega Nebula             mag 6.0  visibility 58/100  5500 ly
  M8 Lagoon Nebula             mag 6.0  visibility 51/100  4100 ly
  NGC 7293 Helix Nebula        mag 7.6  visibility 48/100  655 ly
  IC 434 Horsehead             mag 7.3  visibility 42/100  1375 ly
{"count": 9, "brightest": "M45 Pleiades nebulosity", "nearest_ly": 444, "by_type": {"reflection": 1, "emission": 5, "planetary": 2, "dark": 1}}
```

## Gráfico gerado pelo próprio código

![grafico](assets/grafico.svg)

## Como rodar

Python 3.12+, standard library only. Sem etapa de instalação.

```console
./bin/ara1438 demo
./bin/ara1438 catalog exemplo/catalogo.json
./bin/ara1438 grafico assets/grafico.svg
./bin/ara1438 serve        # http://127.0.0.1:14380
make check
```

## API local

| Route | Description |
|---|---|
| `GET /api/health` | `{"ok":true,"agente":"ara1438","porta":14380}` |
| `GET /api/demo` | catálogo da demo determinística |
| `POST /api/catalog` | `{max_mag, type, aperture_mm, min_score}` → objetos pontuados + resumo |

## Testes

A cobertura trilíngue é testada: a página servida traz os dicionários EN/PT/ES com as mesmas chaves, e os três READMEs existem e se linkam.

```console
make check
```

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:14380`, sem rede externa, sem CDN, sem telemetria, só biblioteca padrão, zero dependências.

## Limites honestos

- Os valores do catálogo são referências arredondadas; distâncias de nebulosas são notoriamente incertas.
- A pontuação de visibilidade é uma heurística de planejamento — escuridão do céu, seeing e filtros mudam tudo.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
