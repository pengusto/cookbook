# Cookbook by Pengusto

Proyecto: **Cookbook by Pengusto** · Repositorio de GitHub: [`pengusto/cookbook`](https://github.com/pengusto/cookbook).

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../../assets/readme/cookbook-banner-storybook-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../../assets/readme/cookbook-banner-storybook-v3.png">
  <img alt="Ilustración generada por IA: el pingüino de Cookbook cocina junto a tarjetas de flujo de trabajo en una cocina de color crema y rojo vino que surge de un recetario abierto." src="../../assets/readme/cookbook-banner-storybook-v3.png">
</picture>

[![MIT](https://img.shields.io/badge/license-MIT-blue)](../../LICENSE) [![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue)](../../README.md#build-and-verify) [![Beta](https://img.shields.io/badge/status-experimental_Beta-orange)](../../docs/public-release-review.md) [![CI](https://img.shields.io/badge/CI-launch_checks-grey)](https://github.com/pengusto/cookbook/actions/workflows/check.yml)

[English](../../README.md) · [Deutsch](README.de.md) · [简体中文](README.zh-CN.md) · [日本語](README.ja.md) · [Español](README.es.md) · [한국어](README.ko.md) · [Português (Brasil)](README.pt-BR.md) · [Français](README.fr.md)

> Machine-translated documentation; no independent fluent-speaker review. Commands, identifiers and paths match the English source.

**Una receta para el siguiente paso de tu conversación de código.**

Cookbook ofrece a quienes desarrollan con Codex o Claude Code 31 flujos concretos: planificar un proyecto, comprobar el progreso, retomar el contexto tras una pausa, revisar antes de compartir y cerrar con un traspaso útil. Elige una receta cuando la necesites; tu entorno y modelo realizan el trabajo.

Elige **preguntas sencillas** o **nombres de cocina**. Ambos estilos se generan desde las mismas instrucciones mantenidas; instala un estilo por entorno.

**Beta pública experimental · 0.14.0.** [Explorar las recetas](https://pengusto.github.io/cookbook/cookbook.html) · [Plain](https://pengusto.github.io/cookbook/cookbook-plain.html)

## Inicio rápido: elige un estilo

Primero instala Codex y/o Claude Code e inicia sesión. Los ejemplos instalan Kitchen; para Plain en Codex usa `--ref plain`. Ambos estilos comparten una identidad de plugin: instala uno a la vez. Compilar paquetes no cambia las instalaciones existentes.

Codex — sin compilación local:

```sh
codex plugin marketplace add pengusto/cookbook --ref kitchen
codex plugin add cookbook-by-pengusto@cookbook-by-pengusto-local
```

Tras instalar, abre una sesión nueva de Codex y prueba:

```text
$ask-the-chef Explica Cookbook y recomienda un flujo para retomar un proyecto tras una pausa larga.
```

La guía explica y recomienda; no ejecuta el flujo recomendado. Para Plain, usa `--ref plain` al instalar y `$how-would-you-handle-this` en la conversación.

Claude Code — ejecuta primero los comandos de compilación y verificación que aparecen abajo:

```sh
claude plugin marketplace add ./dist/kitchen/claude --scope user
claude plugin install cookbook-by-pengusto@cookbook-by-pengusto-local --scope user
```

Antes de cambiar de estilo, guarda una copia del paquete instalado, desinstala únicamente el plugin Cookbook con la herramienta nativa y elimina su registro de marketplace; registra el otro estilo. Evita copias individuales o el antiguo paquete vibe-coding-cookbook en paralelo.

También hay instalación individual; el flujo no debe existir en el destino. El ejemplo crea close-the-kitchen; plain crea can-we-finish.

```sh
python3 scripts/cookbook.py install kill-the-todos --variant kitchen --dest /empty/local/skills
```

Codex: `$close-the-kitchen` · Claude Code: `/cookbook-by-pengusto:close-the-kitchen`

`skills/<stable-id>/` → `catalog.json` → `dist/{plain,kitchen}/{codex,claude}` · `site/downloads/`: 4 plugin ZIPs + 62 individual ZIPs + `SHA256SUMS`.

## Compilar y verificar

Se requieren Git y Python 3.10+; no hacen falta paquetes Python. Instala Codex o Claude Code e inicia sesión por separado. Ejecuta los comandos desde la raíz del repositorio.

```sh
git clone https://github.com/pengusto/cookbook.git
cd cookbook
python3 scripts/launch_check.py
```

## La carta de recetas

Todos los platos con sus ingredientes están en [RECIPES.md](../../RECIPES.md).

| Plain | Kitchen | Qué hace | Cuándo ayuda |
|---|---|---|---|
| How Would You Handle This? | Ask the Chef | Consejos, skills adecuados e introducción a Cookbook | Al empezar o cuando te atascas |
| Find Our Work | Find the Recipe | Encontrar el chat, repositorio o archivo anterior correcto | No sabes dónde está el trabajo anterior o qué versión corresponde |
| Where Does This Chat Belong? | Find the Kitchen | Asignar un chat al proyecto adecuado | Un chat necesita un proyecto |
| Sort and Triage | Sort the Ingredients | Clasificar correos u otros elementos | Una bandeja o colección necesita orden |
| Catch Me Up | Back to the Kitchen | Retomar un proyecto tras una pausa larga | Cuando hace falta recordar objetivos, decisiones y estado actual |
| Where Were We? | What Was I Cooking? | Recuperar objetivos, decisiones y estado | Tras una pausa necesitas el contexto |
| Untangle This Chat | Split the Menu | Ordena la conversación y detecta temas para otros chats | Una conversación se ha vuelto difícil de seguir |
| Help Me Focus | One Dish at a Time | Haz las respuestas más fáciles de seguir y utilizar | Se pide un estilo centrado o adaptado al TDAH |
| How Do I Start? | Prep the Kitchen | De la idea al primer paso verificable | Una idea necesita un comienzo concreto |
| Finish My Prompt | Finish My Order | Completar un prompt iniciado según el contexto | Cuando falta el autocompletado o una idea queda incompleta |
| Which Name Wins? | Name That Dish | Encontrar juntos nombres Plain y Kitchen | Cuando un producto o skill necesita nombres adecuados |
| Which One Wins? | Best on the Menu | Comparar opciones con notas y una nota global | Cuando hay varios productos, herramientas o caminos para elegir |
| You Got This | You’re the Chef | Llevar un objetivo hasta un resultado implementado y verificado | Cuando quieras delegar un objetivo del proyecto y su implementación |
| Set Up ai-dev | Open the Test Kitchen | Preparar un repositorio para trabajo autónomo en ai-dev con pruebas, compilación de prueba y un PR a main tras tu aprobación | Cuando quieres preparar un proyecto una sola vez para trabajar en ai-dev; check solo revisa la configuración existente |
| Am I Making Progress? | Are We Cooking? | Comprobar si el enfoque lleva al objetivo | Quieres saber si el trabajo avanza |
| Why Is It Broken? | Find the Bad Ingredient | Reproducir un fallo actual y verificar una corrección concreta | Hay un fallo ahora; no es una retrospectiva del trabajo anterior |
| Reproduce This Bug | Make It Happen Again | Reproducir un fallo | Cuando conoces el síntoma pero faltan pasos fiables |
| Can We Simplify? | Trim the Recipe | Simplificar un flujo concreto conservando su comportamiento | Complejidad innecesaria en un área, sin reescribir el repositorio |
| Review My Changes | Taste Before Serving | Revisar un cambio para detectar defectos y regresiones concretos | Revisión técnica del diff sin reparaciones automáticas |
| Did I Leak? | Keep the Recipe Secret | Revisar contenido sensible antes de compartir | Quieres compartir archivos o un repositorio |
| Will They Sue Me? | Can I Serve This? | Delimitar cuestiones legales y barreras de uso | Antes de publicar o ante una pregunta concreta |
| Am I Ready to Share? | Ready to Serve | Preparar un proyecto para su publicación | Otros deben entender y usar tu proyecto |
| What Did We Change? | What’s New on the Menu? | Redactar cambios a partir de pruebas | Una versión o una etapa ha terminado |
| Can We Finish? | Close the Kitchen | Cerrar el trabajo o preparar el relevo | Una etapa termina o necesita relevo |
| Here We Go Again | Why Did It Burn? | Aprender de los intentos anteriores | Cuando se repiten errores o consejos sin aplicar |
| Should I Contribute? | Can I Cook This? | Evaluar una contribución | Cuando detectas un problema al usar una herramienta |
| Draft My PR | Plate the Dish | Preparar un borrador local de PR | Cuando quieres que se pueda revisar tu contribución |
| Handle My PR Feedback | Touch Up the Dish | Resolver comentarios de una PR | Cuando una PR abierta recibe nuevos comentarios |
| Clean Up After My PR | Wash Up After Cooking | Limpiar tras una PR | Cuando la PR se integra, cierra o sustituye |
| Catch Up With Upstream | Keep the Recipe Fresh | Actualizar tu trabajo tras cambios en el proyecto original | Cuando cambia el proyecto en el que se basa tu trabajo |
| Rotate the Stack | Check the Fridge | Revisar las herramientas instaladas y decidir qué actualizar o reemplazar | Cuando tus herramientas pueden estar obsoletas, duplicadas o ser reemplazables |

[Perfiles de macOS](../../skills/rotate-the-stack/macos.md)

Otros modos: `$prep-the-kitchen explain <flujo>` explica el código; `$prep-the-kitchen choose <decisión>` compara opciones; `$open-the-test-kitchen check` revisa la configuración existente de `ai-dev` sin cambios; `$ready-to-serve verify-live <destino>` verifica la entrega; `$close-the-kitchen handoff <destino>` prepara el relevo. Plain usa `$how-do-i-start`, `$set-up-ai-dev`, `$am-i-ready-to-share` y `$can-we-finish` con los mismos argumentos. Estas solicitudes solas no autorizan cambios; preparar un relevo no completa una transferencia.

Elige según la situación: [guía](../choosing-workflow.md). Para un fallo actual: `$find-the-bad-ingredient` (Kitchen) o `$why-is-it-broken` (Plain). Para probar un recorrido real: `$youre-the-chef usertest <recorrido>` o `$you-got-this usertest <recorrido>`. Informa de hallazgos sin reparaciones automáticas; no es un estudio con participantes humanos.

Con `$youre-the-chef <objetivo>` o `$you-got-this <objetivo>`, el agente ejecuta el trabajo autorizado y verifica el resultado. `plan` ayuda a decidir el alcance y las tareas pendientes; `gauntlet` añade una revisión iterativa finita y `audit` informa de hallazgos sin una implementación amplia. Invocar un skill no activa un temporizador: un Goal de Codex solicitado explícitamente puede continuar entre turnos; una recurrencia programada requiere una automatización independiente.

## Actualizar

```sh
git status --short
git pull --ff-only
python3 scripts/launch_check.py
```

Confirma o guarda tus cambios antes de actualizar. Compilar actualiza los paquetes locales, no la caché instalada. Guarda el paquete y utiliza la desinstalación/reinstalación nativa para renovarlo. Consulta la guía de Mac. [Mac setup](../../docs/mac-setup.md).

## Sitio web

Las páginas DE/EN siguen el tema claro u oscuro del sistema. Idioma y nombres se cambian por separado; las instrucciones de los skills no se traducen. Inicia la vista previa y abre la URL indicada. El sitio Beta público se aloja en GitHub Pages; la revisión de tiendas es independiente.

```sh
python3 scripts/cookbook.py serve --port 8767
```

`index.html` / `kitchen.html` (DE), `index-en.html` / `kitchen-en.html` (EN). [Website details](../../docs/landing-page.md).

## Límites y estado

Las comprobaciones de paquetes, hashes, enlaces y compilación portátil están automatizadas. El responsable confirmó el selector Desktop con doce skills y la guía de cierre en 0.4.0; la nueva introducción se probó por separado en 0.5.0 con una invocación nativa nueva de Codex. Son pruebas fechadas, no una aceptación visual completa de 0.6.0 ni aprobación en tienda. El Cookbook visual ofrece 12 idiomas de interfaz y temas del sistema/claro/oscuro; no traduce las instrucciones de los flujos. La barra lateral MCP local opcional es un paquete separado.

Las recetas de seguridad y revisión legal orientan las comprobaciones sin garantías. Publicar el repositorio y la web es distinto de enviarlo a la tienda. Se conservan los historiales Git importados y su atribución, incluidas las páginas de contacto históricas aprobadas; los cuatro repositorios GitHub sustituidos se eliminaron con autorización del responsable. [0.5.0 acceptance](../../docs/acceptance-0.5.0.md) · [Release review](../../docs/public-release-review.md).

## Contribuir y licencias

Envía incidencias o pull requests concretos. Edita solo la fuente común de skills y mantén alineados los ocho README. Código y skills originales: MIT; iconos de terceros: avisos MIT/ISC. Las ilustraciones se generaron con IA.

[Contributing](../../CONTRIBUTING.md) · [MIT](../../LICENSE) · [Third-party notices](../../THIRD_PARTY_NOTICES.md) · [Maintenance](../../docs/maintenance.md).

Logo Cookbook existente: contornos Cormorant Garamond bajo SIL OFL. Las ilustraciones de recetas son generadas por IA; no son capturas ni acreditan aceptación en un entorno. [Origen y licencias de recursos](../../THIRD_PARTY_NOTICES.md) · [Guía del logo](../../assets/brand/GUIDE.md).

## Apoya el desarrollo

Si Cookbook te resulta útil, puedes [apoyar mi trabajo de código abierto](https://github.com/sponsors/pengusto).
