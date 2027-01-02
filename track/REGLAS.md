# Reglas del seguimiento

Escritas el 31/12/2026, antes de guardar la primera foto. Versión vigente: 2.

## Qué se guarda
Una foto por semana, los viernes después del cierre, en `fotos/AAAA-MM-DD.json`: score, señal, precio, TIR en dólar MEP, duration, spread y valor justo de cada ON, y el detalle del score de cada emisor.

- Una foto guardada no se modifica ni se borra. Si tiene un error, se anota abajo y la foto queda como está.
- Si menos del 85% de las ONs tiene precio en vivo, no se guarda.
- Si el viernes no hubo rueda, esa semana queda sin foto.
- La primera foto es del jueves 31/12/2026.

## Prueba 1: la señal
Pregunta: ¿las baratas le ganan a las caras?

- Grupos: "Barata" y "Algo barata" contra "Cara" y "Algo cara", según la señal de cada foto. Lo que está fuera de la lectura no entra.
- Retorno: precio más cupones y amortizaciones cobrados, en dólar MEP, entre dos fotos.
- Plazos: 4, 12 y 26 semanas. **El resultado principal es el de 12 semanas**; los otros dos acompañan.
- Comparación: cada ON contra el promedio simple de las ONs de su misma ley y tramo de duration (hasta 2,5; de 2,5 a 5; más de 5). Si en el tramo hay menos de 5, contra todas las de su ley.
- También se informa contra el promedio simple de todas las ONs de la foto.
- Se muestra sin costos y con 0,5% de compra y 0,5% de venta.
- Las ventanas que se pisan no cuentan como casos separados: para sacar conclusiones se usan solo ventanas que no se superponen.
- Las ONs que dejan de cotizar, se rescatan o no pagan siguen en la cuenta con lo último cobrado o su último precio.

## Prueba 2: el score
Pregunta: ¿anticipa qué emisor mejora y cuál empeora?

- Calificación: por cada suba, baja o cambio de perspectiva, se anota el score que tenía el emisor 26 semanas antes, o en la primera foto si no hay tanta historia. El 20% del score sale de la calificación, así que se mira también el score sin esa parte.
- Spread: cambio de spread a 26 semanas de los emisores con score de 7 o más, de 5,5 a 6,9 y de menos de 5,5, contra su mismo tramo de duration.
- Los incumplimientos y canjes se informan uno por uno.

## Prueba 3: carteras modelo
Están en `carteras.json`: dos carteras de ONs en partes iguales.

- Entrada al precio de la primera foto, con 0,5% de comisión en cada compra y en cada venta.
- Los cupones y amortizaciones se suman cuando se cobran, sin reinvertir hasta el próximo cambio.
- Un cambio se anota con fecha y motivo antes de conocer el precio, y se hace al precio de la foto siguiente.
- Comparación: promedio simple de todas las ONs de la primera foto.

## Cambios de fórmulas
Si cambia una fórmula del score, de la señal o del valor justo, se suma uno a la versión en `foto.py` y se anota abajo con fecha. Los resultados se muestran por versión y en total. No se recalcula el pasado con la fórmula nueva.

## Cuándo se mira
- Junio de 2027: revisión corta. Con seis meses no alcanza para concluir.
- Diciembre de 2027: revisión completa.
- Se publica todo el resultado, también lo que dé mal.

## Límites
- Los precios son los de una fuente pública y en las ONs con poca liquidez pueden ser viejos.
- Un año es una sola situación de mercado.

## Registro
- 31/12/2026 · versión 1 · inicio.
- 01/01/2027 · versión 2 · cambia la escala del cualitativo en los 56 emisores: nueva = 6 + (anterior − 6) × 1,5. El orden de los cualitativos no cambia. El mismo día se revisaron a fondo Vista, YPF y PAE. Las fotos de la versión 1 quedan como están; al comparar scores entre versiones hay que tener en cuenta el cambio de escala.
- 02/01/2027 · PN36D sale de la lectura (liq/fvout): es más larga que todas las ONs de ley argentina con las que se arma el cálculo y no tiene comparables. Las fórmulas y las demás señales no cambian.
