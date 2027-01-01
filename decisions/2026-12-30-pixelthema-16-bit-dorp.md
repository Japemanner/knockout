# 2026-12-30: Pixelthema "16-bit dorp"

## Decision
De hele app krijgt de stijl "16-bit dorp", met een dag- en een nachtversie.

## Alternatives considered
Arcade, 1-bit desktop en Nachtstad. Alle vier zijn uitgewerkt voor Command Center en Uren; zie `design/pixel-art/`. Jaap koos het dorp.

## Regels die daaruit volgen
- Illustraties gaan over boksen. De eerste versie van Uren had een moestuin; Jaap liet die vervangen door een boksring.
- Elk hoofdscherm heeft een eigen scène, nooit twee dezelfde: dorp (Command Center), planbord (Borden), kleedkamer (CRUD), ring (Uren), hardloper (Kilometers), persconferentie (Content), werkplaats (Instellingen). Een nieuw hoofdscherm krijgt dus ook een nieuwe scène.
- Pixelify Sans alleen voor vaste koppen, niet voor cijfers of ingevoerde namen: 5 en 4 lezen als S en 8. Daarvoor is Jersey 20.

Gebouwd in PR 27 tot en met 30.
