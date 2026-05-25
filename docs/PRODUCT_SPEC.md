# Product Spec - Quant Intelligence API

## Visión

Construir una capa API para convertir portafolio, macroeconomía, mercado y modelos cuantitativos en decisiones explicables para un Family Office.

## Principios

- No trading automático.
- Recomendaciones explicables.
- Datos primero, agente después.
- Modelos económicos simples pero auditables.
- Machine learning como apoyo, no como caja negra.
- MLOps liviano al inicio.

## Módulos esenciales

### Portfolio
Calcula valor, pesos, exposición por asset class y concentración.

### Risk
Calcula volatilidad, VaR, CVaR, drawdown y riesgo de concentración.

### Macro
Identifica régimen económico con inflación y tasas.

### Signals
Genera señales simples de momentum, volatilidad y riesgo.

### Allocation
Optimiza pesos bajo restricciones.

### Scenario
Simula shocks macro y calcula impacto estimado.

### A/B Testing
Mide si una herramienta de decisión aumenta conversión o reduce tiempo de análisis.

### ML Forecast
Predice retorno a 21 días usando features de retornos y volatilidad.

### Economist Agent
Explica resultados usando outputs de las APIs internas.

## APIs mínimas para producción temprana

- `/portfolio/summary`
- `/risk/summary`
- `/macro/overview`
- `/signals/daily`
- `/allocation/optimize`
- `/risk/scenario`
- `/ab-tests/decision-support`
- `/ml/train-return-model`
- `/economist/daily-brief`
- `/economist/ask`
