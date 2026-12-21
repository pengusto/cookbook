# Choose by the question / Nach der Frage wählen

Choose the situation first, then use the installed naming variant. The guide
recommends one workflow; it does not execute the recommendation. Kitchen and
Plain have the same behavior. These examples use Codex syntax. In Claude Code,
use `/cookbook-by-pengusto:<installed-id>` followed by the same arguments.

Wähle zuerst die Situation, dann die installierte Namensvariante. Die Auswahlhilfe
empfiehlt einen Ablauf, führt ihn aber nicht automatisch aus. Die Beispiele
verwenden Codex-Syntax; für Claude Code gilt die Syntax im Absatz oben.

| Your question / Deine Frage | Plain | Kitchen | Result / Ergebnis |
|---|---|---|---|
| Which workflow fits, or what would you do next? / Welcher Ablauf passt, was würdest du jetzt tun? | How Would You Handle This? | Ask the Chef | Advice, a skill or a short sequence / Rat, ein Skill oder eine kurze Abfolge |
| Where did we start? / Wo hatten wir angefangen? | Find Our Work | Find the Recipe | Verified source match / Bestätigte Originalquelle |
| Where does this chat belong? / Wohin gehört dieser Chat? | Where Does This Chat Belong? | Find the Kitchen | Project recommendation or requested assignment / Projektempfehlung oder beauftragte Zuordnung |
| What needs attention? / Was ist zu tun? | Sort and Triage | Sort the Ingredients | Scoped triage and requested organization / Einordnung und beauftragte Sortierung |
| I have been away. / Ich war länger weg. | Catch Me Up | Back to the Kitchen | Project reentry checked against today / Wiedereinstieg mit aktuellem Abgleich |
| What did I originally ask? / Was wollte ich ursprünglich? | Where Were We? | What Was I Cooking? | This chat’s goal and decisions / Ziel und Entscheidungen dieses Chats |
| This chat is tangled. / Dieser Chat ist unübersichtlich. | Untangle This Chat | Split the Menu | Overview and selected chat handoffs / Überblick und ausgewählte Chat-Übergaben |
| Make replies easier to focus on. / Antworten übersichtlicher machen. | Help Me Focus | One Dish at a Time | Adapted communication / Angepasste Kommunikation |
| Where do I start? / Wie fange ich an? | How Do I Start? | Prep the Kitchen | Small next step / Kleiner nächster Schritt |
| Finish my request. / Formuliere meinen Auftrag fertig. | Finish My Prompt | Finish My Order | Draft only / Nur Prompt-Entwurf |
| What should I call it? / Wie soll es heißen? | Which Name Wins? | Name That Dish | Ranked name options / Namensvorschläge |
| Which option is best? / Welche Option ist die beste? | Which One Wins? | Best on the Menu | School grades per criterion and an overall grade / Schulnoten pro Kriterium und Gesamtnote |
| Does this journey work? / Funktioniert dieser Nutzerablauf? | You Got This `usertest` | You’re the Chef `usertest` | Observed journey findings / Befunde aus tatsächlichen Aktionen |
| How much work is left? / Wie viel Arbeit steht noch an? | You Got This `plan` | You’re the Chef `plan` | Scoped work plan / Eingegrenzter Arbeitsplan |
| Build this for me. / Setze das um. | You Got This | You’re the Chef | Verified implementation / Geprüfte Umsetzung |
| Make this repo ready for autonomous work on ai-dev. / Dieses Repo für selbstständige Arbeit auf ai-dev einrichten. | Set Up ai-dev | Open the Test Kitchen | `ai-dev` branch, `AGENTS.md` rules, CI and test build (`check` inspects only) / Branch `ai-dev`, Regeln in `AGENTS.md`, CI und Testbuild (`check` prüft nur) |
| Are we getting anywhere? / Kommen wir voran? | Am I Making Progress? | Are We Cooking? | Course check / Kursprüfung |
| This fails now. / Das schlägt gerade fehl. | Why Is It Broken? | Find the Bad Ingredient | Reproduction, cause, requested fix / Reproduktion, Ursache, beauftragter Fix |
| Can it be simpler? / Geht das einfacher? | Can We Simplify? | Trim the Recipe | Behavior-preserving reduction / Vereinfachung mit gleichem Verhalten |
| Review this change. / Prüfe diese Änderung. | Review My Changes | Taste Before Serving | Concrete diff findings / Konkrete Diff-Befunde |
| Could I leak something? / Könnte ich etwas offenlegen? | Did I Leak? | Keep the Recipe Secret | Sensitive-content review / Prüfung sensibler Inhalte |
| What product/legal risks apply? / Welche Produkt- und Rechtsfragen gelten? | Will They Sue Me? | Can I Serve This? | Scoped review with evidence / Eingrenzung mit Belegen |
| Can others use this repo? / Können andere das Repo nutzen? | Am I Ready to Share? | Ready to Serve | Sharing preparation / Vorbereitung zum Teilen |
| What changed? / Was hat sich geändert? | What Did We Change? | What’s New on the Menu? | Release notes / Änderungsnotizen |
| Can we stop here? / Können wir aufhören? | Can We Finish? | Close the Kitchen | Completion, cleanup review, handoff / Abschluss, Aufräumprüfung, Übergabe |
| How does it work? / Wie funktioniert das? | How Do I Start? `explain` | Prep the Kitchen `explain` | Code-path explanation / Erklärung des Codepfads |
| Which option fits? / Welche Option passt? | How Do I Start? `choose` | Prep the Kitchen `choose` | Grounded recommendation / Begründete Empfehlung |
| Is it really delivered? / Ist es wirklich ausgeliefert? | Am I Ready to Share? `verify-live` | Ready to Serve `verify-live` | Delivery evidence and gaps / Auslieferungsnachweise und Lücken |
| Continue on another machine. / Auf anderem Rechner fortsetzen. | Can We Finish? `handoff` | Close the Kitchen `handoff` | Destination-specific preparation / Zielbezogene Vorbereitung |
| Why does this keep happening? / Warum passiert das immer wieder? | Here We Go Again | Why Did It Burn? | Patterns and preventive lessons / Muster und Vorbeugung |
| Is this worth an upstream contribution? / Lohnt sich ein Beitrag? | Should I Contribute? | Can I Cook This? | Upstream fit, feasibility and next step / Passung, Machbarkeit und nächster Schritt |
| How do I prepare my PR? / Wie bereite ich meinen PR vor? | Draft My PR | Plate the Dish | Local draft using the project template / Lokaler Entwurf nach Projektvorlage |
| What should I address in this review? / Was steht aus dem Review an? | Handle My PR Feedback | Touch Up the Dish | Current threads and CI, verified fixes on request / Aktuelle Threads und CI, geprüfte Fixes auf Auftrag |
| What can I clean up after the PR? / Was kann nach dem PR weg? | Clean Up After My PR | Wash Up After Cooking | Integration check, local cleanup and fork assessment / Übernahmeprüfung, lokales Aufräumen und Fork-Bewertung |
| Upstream changed. Does my work still fit? / Upstream hat sich geändert. Passt meine Arbeit noch? | Catch Up With Upstream | Keep the Recipe Fresh | Each own change classified and retested / Jede eigene Änderung eingeordnet und neu getestet |
| Are my installed tools still current and the best choice? / Sind meine installierten Tools noch aktuell und die beste Wahl? | Rotate the Stack | Check the Fridge | Inventory, status and alternatives per tool, updates after backup / Bestand, Status und Alternativen je Tool, Updates nach Backup |
| How can I reproduce it? / Wie kann ich den Fehler reproduzieren? | Reproduce This Bug | Make It Happen Again | Minimal steps or a concrete test handoff / Minimale Schritte oder konkreter Testauftrag |

A skill invocation and `gauntlet` do not schedule future turns. For longer
Codex work, an explicitly requested Goal can continue toward a defined outcome
at idle boundaries; a timed recurrence requires a separate host automation.
The skill first checks the remaining work, presents suitable options and lets
the user choose. Availability, permissions and stopping conditions depend on
the host.

Ein Skill-Aufruf und `gauntlet` planen keine späteren Turns. Für längere Arbeit
kann ein ausdrücklich gewünschtes Codex Goal bei Leerlauf an einem definierten
Ziel weiterarbeiten; ein Zeitplan braucht eine separate Host-Automation.
Der Skill prüft zunächst die verbleibende Arbeit, stellt passende Optionen vor
und lässt den Nutzer wählen. Verfügbarkeit, Berechtigungen und Abbruchbedingungen
hängen vom Host ab.

## Examples / Beispiele

```text
$find-the-bad-ingredient Saving reports success, but changes disappear after reload. Find and fix the cause.
$why-is-it-broken Investigate the failing build; do not edit files.
$youre-the-chef usertest Create, save, reload and reopen a draft in the local test environment. Report findings without fixes.
$you-got-this usertest Prüfe das Formular mit Tastatur und schmalem Bildschirm. Nur Befunde, keine Änderungen.
```

`usertest` is an agent-run journey check, not a study with human participants.
It adds no separate skill. Missing interaction tools remain a coverage gap.
Real payments, external messages and production mutations require specific
authorization. Requested fixes are retested against the original journey.

`usertest` prüft einen echten Bedienablauf durch den Agenten; es ist keine
Studie mit Menschen und kein zusätzlicher Skill. Fehlende Interaktionswerkzeuge
bleiben eine Prüflücke. Reale Zahlungen, Nachrichten und produktive Änderungen
brauchen einen konkreten Auftrag. Beauftragte Fixes werden am ursprünglichen
Ablauf nachgeprüft.

## More focused examples / Weitere gezielte Beispiele

```text
$taste-before-serving Review the selected settings diff for regressions; report findings without edits.
$trim-the-recipe Simplify this export path while preserving its public format and errors.
$find-the-recipe Find the earlier scanner-comparison chat or handoff; do not move anything.
$find-the-kitchen Ordne diesen Chat dem passenden Projekt zu.
$prep-the-kitchen explain how a saved draft reaches the database
$prep-the-kitchen choose whether this project needs another state library
$ready-to-serve verify-live Compare the intended release with the package users actually receive.
$close-the-kitchen handoff Prepare the next work block for the other machine, including its first verification step.
```

Code review inspects a bounded change; usertest exercises a real user journey.
Simplification preserves contracts; debugging corrects a current defect. Finding
work locates its source before a recap or reentry. An explanation, comparison,
review or lookup alone does not authorize edits. `verify-live` observes delivery;
it does not publish. `handoff` prepares context; actual sending or host transfer
requires the user's corresponding instruction.

For related work, choose by the current question rather than running every
recipe: use a diff review for changed code, a journey check for an actual user
flow, a secret scan for sensitive repository content, and a product/legal review
for the applicable product obligations. Each supplies different evidence; none
substitutes for device, provider or human acceptance that is still pending.
When implementing several agreed tickets, the execution workflow can reuse the
project's plan and later pass its checked results and open acceptance to the
closing workflow. A prompt asking only for review remains read-only; a request
to fix or simplify authorizes the corresponding reversible work in scope.

Code-Review untersucht die Änderung; usertest durchläuft den Bedienablauf.
Vereinfachung erhält Verträge; Debugging behebt einen aktuellen Fehler. Die Suche
findet die Quelle vor Rückblick oder Wiedereinstieg. Erklär-, Vergleichs-, Review-
und Suchaufträge allein erlauben keine Änderungen. `verify-live` prüft und
veröffentlicht nicht. `handoff` bereitet Kontext vor; Versand oder Hostwechsel
brauchen den entsprechenden Auftrag.

Wähle bei zusammenhängender Arbeit nach der aktuellen Frage: Ein Diff-Review
prüft Änderungen, ein Nutzertest einen tatsächlichen Bedienablauf, ein Secret-Scan
sensible Repository-Inhalte und ein Produkt-/Rechtsreview die anwendbaren
Produktpflichten. Sie liefern unterschiedliche Nachweise; keiner ersetzt eine
noch offene Geräte-, Anbieter- oder menschliche Abnahme. Bei mehreren vereinbarten
Tickets kann der Umsetzungsskill den bestehenden Projektplan verwenden und seine
geprüften Ergebnisse samt offener Abnahme an den Abschlussskill übergeben. Ein
reiner Review-Auftrag bleibt lesend; ein Auftrag zum Beheben oder Vereinfachen
erlaubt die zugehörigen reversiblen Änderungen im vereinbarten Umfang.
