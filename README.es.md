# ARA 1438 — Nebula Catalog

[English](README.md) · [Português](README.pt-BR.md)

![demo](assets/demo.gif)

<img src="assets/logo.svg" width="96" alt="logo">

> Catálogo de nebulosas y objetos de cielo profundo, puntuado para la apertura de tu telescopio.

La interfaz web es totalmente trilingüe (EN por defecto, PT, ES), con selector visible y preferencia guardada.

## Qué hace

- Catálogo integrado de 12 nebulosas (emisión, planetaria, reflexión, oscura, remanente de supernova) con magnitud, tamaño angular y distancia.
- Puntuación de visibilidad 0–100 desde la magnitud integrada, el brillo superficial medio y la magnitud límite del telescopio para tu apertura.
- Interfaz de tarjetas-nube de gas con filtros de magnitud/apertura/tipo; el CLI `catalog` recibe una consulta JSON.

![print](assets/print.png)

## Demo (determinista, sin conexión)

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

## Gráfico generado por el propio código

![grafico](assets/grafico.svg)

## Cómo ejecutarlo

Python 3.12+, standard library only. Sin paso de instalación.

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
| `GET /api/demo` | catálogo de la demo determinista |
| `POST /api/catalog` | `{max_mag, type, aperture_mm, min_score}` → objetos puntuados + resumen |

## Pruebas

La cobertura trilingüe está probada: la página servida trae los diccionarios EN/PT/ES con las mismas claves, y los tres README existen y se enlazan.

```console
make check
```

## Privacidad

Local y privado: el servidor escucha solo en `127.0.0.1:14380`, sin red externa, sin CDN, sin telemetría, solo biblioteca estándar, cero dependencias.

## Límites honestos

- Los valores del catálogo son referencias redondeadas; las distancias a nebulosas son notoriamente inciertas.
- La puntuación de visibilidad es una heurística de planificación: oscuridad del cielo, seeing y filtros lo cambian todo.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
