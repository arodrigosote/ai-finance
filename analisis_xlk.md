# Análisis Técnico y Económico de XLK

## Objetivo

Construir una base de datos y herramientas de análisis para estudiar el comportamiento histórico del ETF tecnológico XLK, identificar patrones, caídas, volatilidad y posibles señales importantes del mercado.

---

# 1. Datos principales a obtener

## OHLCV

Estos son los datos más importantes del mercado.

| Campo | Significado |
|---|---|
| Open | Precio de apertura |
| High | Precio máximo |
| Low | Precio mínimo |
| Close | Precio de cierre |
| Volume | Volumen operado |

Con estos datos se pueden construir:
- tendencias
- volatilidad
- momentum
- velas japonesas
- soportes y resistencias
- rompimientos
- indicadores técnicos

---

# 2. Rendimientos (Returns)

Los returns muestran cuánto subió o bajó el precio respecto al periodo anterior.

Fórmula:

R_t = (P_t - P_{t-1}) / P_{t-1}

Esto permite:
- detectar días fuertes
- medir desempeño
- encontrar caídas importantes
- calcular estadísticas

---

# 3. Volatilidad

La volatilidad mide qué tan agresivamente se mueve el mercado.

Es importante para:
- detectar pánico
- detectar euforia
- medir riesgo

Se puede calcular con:
- desviación estándar
- ATR
- rolling volatility

Ejemplos:
- volatilidad de 20 días
- volatilidad de 50 días

---

# 4. Drawdowns (Caídas)

Un drawdown mide cuánto cayó el activo desde un máximo reciente.

Ejemplo:
- máximo: 200
- mínimo posterior: 160

Drawdown:
-20%

Esto sirve para detectar:
- crashes
- correcciones
- bear markets
- periodos de estrés

---

# 5. Medias móviles

Las moving averages ayudan a identificar tendencias.

Las más usadas:

| Media | Uso |
|---|---|
| MA20 | Tendencia corta |
| MA50 | Tendencia media |
| MA200 | Tendencia larga |

---

## Señales importantes

### Golden Cross
La MA50 cruza arriba de la MA200.

### Death Cross
La MA50 cruza abajo de la MA200.

---

# 6. Volumen relativo

No solo importa el volumen absoluto.

También importa si el volumen es anormal respecto al promedio.

Fórmula aproximada:

Volumen actual / volumen promedio

Esto ayuda a detectar:
- interés institucional
- movimientos importantes
- rompimientos reales
- cambios de tendencia

---

# 7. Momentum

El momentum mide la fuerza del movimiento del precio.

Indicadores comunes:
- RSI
- MACD
- ROC

Ejemplo simple:

momentum = close_actual - close_hace_10_dias

---

# 8. Correlaciones

Es importante comparar XLK contra otros activos o variables.

Ejemplos:
- QQQ
- S&P 500
- NVIDIA
- tasas de interés
- bonos
- dólar

Esto permite hacer análisis macroeconómico.

Ejemplo:
- cuando suben tasas, XLK puede caer

---

# 9. Gap Analysis

Un gap ocurre cuando hay un salto entre cierre y apertura.

Ejemplo:
- cierre: 200
- apertura: 190

Gap:
-5%

Los gaps suelen indicar:
- miedo
- eventos importantes
- earnings
- noticias macroeconómicas

---

# 10. Regímenes del mercado

Objetivo:
detectar el estado general del mercado.

Ejemplos:
- bull market
- bear market
- consolidación
- alta volatilidad
- baja volatilidad

---

# 11. Holdings de XLK

XLK está muy concentrado en pocas empresas grandes.

Es importante guardar:
- peso de Apple
- peso de Microsoft
- peso de NVIDIA

Porque estas empresas afectan mucho al ETF.

---

# 12. Dataset ideal

## Datos originales

| Fecha | Open | High | Low | Close | Volume |
|---|---|---|---|---|---|

---

## Datos calculados

| Campo | Uso |
|---|---|
| Return % | Rendimiento |
| Drawdown | Caídas |
| MA20 | Tendencia corta |
| MA50 | Tendencia media |
| MA200 | Tendencia larga |
| Volatility20 | Volatilidad |
| RSI | Momentum |
| RelativeVolume | Actividad |
| Gap % | Saltos |
| Regime | Estado del mercado |

---

# 13. Objetivo del análisis

Encontrar:
- patrones antes de caídas
- señales de debilidad
- señales de fortaleza
- cambios de tendencia
- volatilidad anormal
- comportamiento histórico

---

# 14. Flujo recomendado

## Fase 1
Descargar:
- OHLCV diario de XLK

---

## Fase 2
Calcular:
- returns
- drawdowns
- volatilidad
- medias móviles

---

## Fase 3
Encontrar:
- peores días
- mejores días
- patrones antes de caídas

---

## Fase 4
Visualizar:
- tendencias
- volumen
- volatilidad
- eventos extremos

---

# 15. Herramientas recomendadas

## Python

Librerías útiles:

```python
pandas
numpy
matplotlib
plotly
yfinance
scipy
ta
```

---

# 16. Primer objetivo real

El objetivo inicial NO es predecir el mercado.

El primer objetivo debe ser:

> aprender cómo se comporta XLK matemáticamente y estructuralmente.

