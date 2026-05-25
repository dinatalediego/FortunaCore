# Daily Operating Playbook

Objetivo: usar la API como robot economista operativo.

## Rutina de 10 minutos

1. Abrir `/docs`.
2. Ejecutar `/portfolio/summary`.
3. Ejecutar `/risk/summary`.
4. Ejecutar `/macro/overview`.
5. Ejecutar `/signals/daily`.
6. Ejecutar `/economist/daily-brief`.
7. Enviar `/reports/send-daily-brief` si SMTP está activo.
8. Revisar `/reports/recommendation-log`.

## Preguntas que debe responder cada mañana

- ¿Cuál es el principal riesgo hoy?
- ¿Qué activo domina la concentración?
- ¿El régimen macro favorece riesgo o defensa?
- ¿Qué señales cambiaron?
- ¿Necesitamos liquidez adicional?
- ¿Alguna decisión requiere comité?

## Uso semanal

- Correr `/scenarios/templates`.
- Correr `/scenarios/run` para recesión, inflación y crash de equity.
- Revisar A/B test en `/ab-tests/decision-support`.
- Entrenar modelo en `/ml/train-return-model`.
- Comparar recomendaciones contra outcomes reales.

## Uso mensual

- Actualizar holdings.
- Actualizar precios.
- Actualizar macro.
- Actualizar decisiones históricas.
- Revisar reglas en `family_office_policy.csv`.
- Ajustar límites de concentración y liquidez.

## Regla de oro

El robot recomienda. El humano aprueba. Ningún endpoint ejecuta trades.
