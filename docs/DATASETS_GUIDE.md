# Datasets Guide

Todos los datasets de prueba viven en `data/sample`.

## assets.csv

Catálogo de activos.

## asset_prices.csv

Precios históricos sintéticos por activo. Alimenta retornos, riesgo, señales y ML.

## portfolio_holdings.csv

Posiciones del portafolio.

Columnas típicas:

```text
portfolio_id, asset_id, quantity, as_of_date
```

## macro_indicators.csv

Indicadores macro sintéticos.

## real_estate_properties.csv

Activos inmobiliarios de prueba.

## ab_test_decision_support.csv

Dataset para validar si un soporte de decisión mejora conversión/decisión.

## family_office_policy.csv

Reglas de inversión del Family Office.

## investment_decisions.csv

Histórico de decisiones para que el robot aprenda de resultados.

## scenario_templates.csv

Escenarios macro/mercado disponibles para stress testing.

## Cómo reemplazar data sintética por data real

1. Mantén nombres de columnas.
2. Reemplaza CSVs en `data/sample`.
3. Reinicia API.
4. Corre `python scripts/smoke_test.py`.
5. Revisa resultados en `/docs`.
