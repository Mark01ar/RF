# Datos del analizador de ONs

Se regeneran solos en cada publicación del analizador. Las claves no cambian de nombre; si algún día hace falta un cambio, sube el campo `version`.

| Archivo | Contenido |
|---|---|
| `ons.json` | Una fila por ON (`ons`) y por bono soberano (`soberanos`): tickers MEP/cable/pesos, emisor, nota del emisor (0–10), TIR MEP y cable, duration modificada, precio (sucio) e interés corrido, valor relativo (−3 a +3, positivo = barata), cupón, vencimiento, ley, calificaciones, amortiza, valor residual, monto emitido. En `emisores`, el resumen de cada ficha (por qué tiene esa nota, fortalezas y riesgos). |
| `flujos.json` | Calendario completo de pagos por ticker: fecha, cupón y amortización cada 100 nominales originales, moneda de pago. |
| `historial.json` | Precios de cierre diarios en dólar MEP (sucios) desde el inicio de cada serie, y en `pagos_sumados` los pagos que el índice suma a cada ticker. |
| `indice.json` | Índice de retorno total de ONs (ponderado por monto emitido) y de soberanos (igual peso), base 100. |
| `macro.json` | Dólar MEP y cable (AL30), canje MEP–cable, CER e inflación mensual INDEC. |

Ningún archivo contiene datos de clientes.
