---
name: agent-evals
description: Arma un conjunto fijo de evals para comparar dos configuraciones de un agente (modelo, arnés, skill, prompt o herramienta) o para validar un cambio antes de adoptarlo. Define qué es una tarea terminada, los criterios de aceptación, los calificadores, un conjunto de reserva, un presupuesto de iteración y el registro de corridas. Usar cuando pidan medir, comparar o decidir si un agente, una skill o un modelo local anda mejor, y antes de ajustar prompts o skills iterando. No sirve para benchmarks públicos, para entrenar modelos ni para tareas que se hacen una sola vez.
---

# agent-evals

Método para que una comparación entre dos configuraciones de un agente sea creíble. Está reorganizado para un laboratorio de una persona a partir del artículo de Anthropic «How Anthropic's engineers turn ideas into AI agents» (2026-12-07). Las razones y lo que agrega esta skill están en `references/metodo.md`: leelo solo si necesitás justificar un paso.

## Cuándo usarla
- Piden comparar dos configuraciones: modelo, arnés, skill, prompt o herramienta.
- Piden saber si un cambio «anda mejor».
- Se va a ajustar un prompt o una skill iterando.
- Cambió la versión de un modelo o de un arnés y hay que saber si algo empeoró.

Si el trabajo tiene reglas fijas que se pueden escribir, no uses una eval: escribí código y probalo con tests. La eval es para lo que necesita juicio del modelo.

## Pasos
1. **Definir «terminada»** en una frase por tarea: qué la dispara, qué entradas tiene y cómo se ve el resultado correcto. Si no cabe en una frase, la tarea no está lista: pedile al usuario que la aclare.
2. **Fijar los criterios de aceptación antes de correr nada**, por escrito en el archivo del conjunto (`templates/eval-set.json`): meta de aciertos, errores críticos que nunca pueden pasar, qué requiere revisión humana y la métrica de costo (tokens totales por tarea terminada). Si después hay que cambiarlos, anotá por qué y guardá el conjunto como versión nueva.
3. **Armar el conjunto con entradas reales y congeladas.** Copialas tal como el agente las ve, sin limpiarlas ni elegir las fáciles. La mezcla de casos comunes, bordes y difíciles tiene que parecerse a la real. Guardá, junto a cada caso, **el motivo** de la respuesta correcta y no solo la etiqueta. Enmascará los datos sensibles antes de guardarlos. Los datos inventados sirven solo para un primer prototipo.
4. **Separar un conjunto de reserva** (como punto de partida, un tercio de los casos; es un valor de esta skill, no del artículo) y no mirarlo mientras se ajusta.
5. **Un calificador por caso, escrito antes de correr.** Código si la respuesta se puede comparar; una rúbrica si hace falta juicio. Si califica un modelo, revisá una muestra a mano. Pesá cada error por lo que cuesta: un error omitido suele costar más que una falsa alarma.
6. **Correr todo el conjunto, varias veces por caso** (los modelos chicos son ruidosos y una corrida buena no prueba nada). Registrá por corrida, en `templates/registro-de-corridas.md`: aprobada o no, tokens de entrada y de salida, tiempo y las versiones del modelo, del arnés y de la skill.
7. **Antes de cambiar algo, leer las trazas de las fallas y agruparlas por causa.** Arreglá la causa más frecuente, no el último caso. Cambiá **una** cosa, volvé a correr todo y confirmá que nada empeoró. A veces el error está en la respuesta de referencia y no en el agente: corregila, anotalo y guardá el conjunto como versión nueva.
8. **Antes de dar por buena una mejora, correr el conjunto de reserva.** Si mejora en los casos de ajuste y no en los de reserva, se ajustó al conjunto: revertí el cambio.
9. **Poner un presupuesto y una regla de parada antes de iterar:** máximo de rondas y de tokens. Para los chequeos rápidos usá un subconjunto y dejá la corrida completa para los cambios que valgan la pena. Si tres rondas seguidas no mejoran, pará y reportá (el tres es un valor de esta skill).
10. **Reportar** una tabla de configuración A contra B: tareas terminadas, tokens por tarea terminada, tiempo, fallas por causa. Decí qué no se pudo medir.

## Trampas
- Cambiar el conjunto entre corridas sin anotarlo: la diferencia puede venir del conjunto y no del agente.
- Dar una tarea por terminada porque el modelo dijo «listo»: lo decide el calificador.
- Contar solo los tokens del intento que salió bien: contá todos los intentos, también los fallidos.
- Comparar sin anotar la versión del modelo o del arnés.
- Mover la vara de aceptación después de ver los resultados.

## Qué NO hace
- No corre los modelos ni mide tokens por sí sola: usa lo que informe el arnés o el servidor (por ejemplo `llama-server`).
- No reemplaza la revisión de una persona en acciones irreversibles.
- No está probada con ningún modelo: se armó desde un artículo, sin ejecutarla.

## Antes de entregar, comprobá
- El conjunto tiene versión, criterios escritos antes de las corridas, reserva separada y un calificador por caso.
- Cada corrida registra las versiones del modelo, del arnés y de la skill.
- El informe dice qué no se pudo medir.
