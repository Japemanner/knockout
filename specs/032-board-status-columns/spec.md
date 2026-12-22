# Feature Specification: Vier vaste bordkolommen met een statusveld per kaart

**Feature Branch**: `032-board-status-columns`

**Created**: 2026-12-22

**Status**: Draft

**Input**: User description: "Ik wil de standaard opzet van de borden aanpassen. Elk bord heeft nu backlog, doing, done. Dat wordt: backlog, doing, waiting, done. Daarbij wordt het vak deadline weg gehaald en vervangen door status. Elke kolom van het bord heeft een vaste status en deze zijn: backlog = nog te doen, doing = onderhanden, waiting = wachten op reactie, done = gedaan"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Elk bord heeft vier vaste kolommen (Priority: P1)

Ik open een bord en zie vier kolommen in een vaste volgorde: Backlog, Doing, Waiting en Done. Tussen Doing en Done staat de nieuwe kolom Waiting. Ik kan geen kolommen toevoegen, hernoemen, verplaatsen of verwijderen; de structuur ligt vast. Maak ik een nieuw bord aan, dan heeft dat bord direct dezelfde vier kolommen. Mijn bestaande borden hebben de nieuwe kolom er automatisch bij gekregen en al mijn kaarten staan nog precies in de kolom waar ze stonden.

**Why this priority**: Dit is de kern van de vraag. Zonder de vierde kolom bestaat er geen plek voor werk waarop je wacht, en zonder vaste volgorde is de rest van de feature (status per kolom) niet eenduidig.

**Independent Test**: Kan volledig getest worden door een bestaand bord en een nieuw bord te openen en te controleren dat beide exact vier kolommen in de volgorde Backlog, Doing, Waiting, Done tonen, dat de kaarten op het bestaande bord in hun oude kolom staan en dat er nergens een mogelijkheid is om de kolomstructuur te wijzigen.

**Acceptance Scenarios**:

1. **Given** ik open een bestaand bord, **When** het bord geladen is, **Then** zie ik precies vier kolommen in de volgorde Backlog, Doing, Waiting, Done.
2. **Given** een bestaand bord met kaarten in Backlog, Doing en Done, **When** de nieuwe kolom Waiting is toegevoegd, **Then** staat elke kaart nog in dezelfde kolom als voorheen en is er geen kaart verdwenen.
3. **Given** ik maak een nieuw bord aan, **When** het bord opent, **Then** heeft het direct de vier vaste kolommen in de juiste volgorde.
4. **Given** ik bekijk een bord, **When** ik zoek naar kolombeheer, **Then** is er geen mogelijkheid om een kolom toe te voegen, te hernoemen, te verplaatsen of te verwijderen.
5. **Given** het bord toont de vier kolommen, **When** ik de kolomkoppen lees, **Then** staat bij elke kolom ook de bijbehorende status zichtbaar (Nog te doen, Onderhanden, Wachten op reactie, Gedaan).
6. **Given** de Done-kolom, **When** ik het bord open, **Then** start Done ingeklapt zoals nu en start Waiting uitgeklapt.

---

### User Story 2 - Status in plaats van deadline op een kaart (Priority: P1)

Ik open een kaart en zie geen deadline-veld meer. Ook een statusveld staat er niet: de status hoort bij de kolom en is bovenaan die kolom te lezen in gewone taal — Nog te doen, Onderhanden, Wachten op reactie of Gedaan. Verplaats ik de kaart naar een andere kolom, dan hoort de kaart automatisch bij de status van die kolom. Bij het snel vastleggen van een kaart en op de kaarttegel is evenmin een deadline of een status te zien.

**Why this priority**: Dit is de tweede expliciete wens. Deadline verdwijnt als gegeven dat de gebruiker zelf moet onderhouden en wordt vervangen door een status die automatisch klopt met de plek van de kaart.

**Independent Test**: Kan volledig getest worden door een kaart te openen en te controleren dat er geen deadline-veld is maar wel een status, de kaart naar een andere kolom te slepen en te controleren dat de status meeverandert, en daarna de pagina te herladen om te zien dat de wijziging bewaard is.

**Acceptance Scenarios**:

1. **Given** ik open het detailvenster van een kaart in Backlog, **When** het venster opent, **Then** is er geen deadline-veld en ook geen statusveld of statusbadge.
2. **Given** kaarten in Backlog, Doing, Waiting en Done, **When** ik de kolomhoofden bekijk, **Then** tonen die de status "Nog te doen", "Onderhanden", "Wachten op reactie" en "Gedaan".
3. **Given** een kaart in Backlog, **When** ik die naar Waiting sleep, **Then** toont de kaart direct de status "Wachten op reactie" en blijft dat zo na herladen van de pagina.
4. **Given** ik maak een nieuwe kaart aan in een kolom, **When** de kaart verschijnt, **Then** heeft de kaart de status van die kolom zonder dat ik die zelf hoef te kiezen.
5. **Given** ik gebruik het snel vastleggen van een kaart, **When** het formulier opent, **Then** wordt niet om een deadline gevraagd en is er ook geen statusveld.
6. **Given** een kaart op het bord of in het command center, **When** ik de kaart bekijk, **Then** zie ik geen deadline en geen status op de kaart; de status staat in het kolomhoofd.
7. **Given** een subtaak van een kaart, **When** ik de subtaak en de moederkaart bekijk, **Then** tonen beide geen deadline en geen status; ze horen bij de status van hun kolom.

---

### User Story 3 - Status blijft overal consistent (Priority: P2)

Dezelfde kaart kan op meerdere plekken zichtbaar zijn: op het bord zelf en in het kanban-overzicht op het command center. De status die ik daar zie, is altijd dezelfde en verandert direct mee als ik de kaart verplaats, waar ik dat ook doe. Verplaats ik een kaart in het command center, dan staat die op het bronbord in dezelfde kolom en met dezelfde status. Verplaats ik een kaart naar Done, dan geldt de bestaande regel: de ster wordt uitgezet.

**Why this priority**: Een status die per scherm verschilt, maakt het veld onbetrouwbaar. Deze verhaallijn borgt dat de nieuwe status één waarheid heeft, ook in de tweede weergave waar het bord al verschijnt.

**Independent Test**: Kan volledig getest worden door één gesterde kaart te verplaatsen via het command center en te controleren dat het bronbord dezelfde kolom en status toont, en door op het bord zelf te verplaatsen en te controleren dat het command center meeverandert.

**Acceptance Scenarios**:

1. **Given** het kanban-overzicht op het command center, **When** het geladen is, **Then** toont het vier kolommen: Backlog, Doing, Waiting, Done.
2. **Given** een gesterde kaart in Backlog, **When** ik die in het command center naar Waiting sleep, **Then** staat de kaart op het bronbord in Waiting met status "Wachten op reactie".
3. **Given** een gesterde kaart op het bronbord in Doing, **When** ik die op het bord naar Waiting sleep, **Then** toont het command center de kaart in Waiting.
4. **Given** een kaart die ik naar Done verplaats, **When** de verplaatsing is voltooid, **Then** is de status "Gedaan" en is de ster van de kaart uitgezet volgens de bestaande regel.
5. **Given** ik heb een kaart verplaatst, **When** ik de pagina herlaad of opnieuw open, **Then** staat de kaart nog in dezelfde kolom met dezelfde status.

---

### Edge Cases

- **Bestaande borden zonder de nieuwe kolom**: bij het laden moet een bord met drie kolommen niet stuklopen; het moet de vier vaste kolommen tonen en de bestaande kaarten behouden.
- **Kaarten met een oude deadline-waarde**: er mogen geen gegevens verloren gaan en er mag geen verwarrende datum meer als deadline in beeld komen.
- **Gearchiveerde kaarten en subtaken**: die verschijnen niet als losse kaart, maar de status van wat wel zichtbaar is, moet kloppen.
- **Lege kolom**: een lege Waiting-kolom toont de bestaande lege staat en blijft een geldige sleepbestemming.
- **Status zonder verplaatsing**: omdat de status alleen uit de kolom volgt, mag er geen situatie ontstaan waarin een kaart een status toont die niet bij zijn kolom hoort; de status is nooit los te kiezen.
- **Fout bij verplaatsen**: mislukt het verplaatsen, dan blijft de kaart in de oude kolom met de oude status staan en krijgt de gebruiker een foutmelding.
- **Toegang**: een gebruiker ziet uitsluitend de borden en kaarten van zichzelf; de nieuwe status verandert niets aan wie wat mag zien.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: Elk bord MUST exact vier kolommen hebben, in deze vaste volgorde: Backlog, Doing, Waiting, Done.
- **FR-002**: De applicatie MUST geen mogelijkheid bieden om kolommen toe te voegen, te hernoemen, te verplaatsen of te verwijderen.
- **FR-003**: Elke kolom MUST een vaste status hebben: Backlog = "Nog te doen", Doing = "Onderhanden", Waiting = "Wachten op reactie", Done = "Gedaan".
- **FR-004**: Een nieuw bord MUST direct met de vier vaste kolommen worden aangemaakt.
- **FR-005**: Bestaande borden MUST de kolom Waiting krijgen tussen Doing en Done, zonder kaartverlies en zonder dat bestaande kaarten van kolom veranderen.
- **FR-006**: De status van een kaart MUST volgen uit de kolom waarin de kaart ligt; er bestaat geen tweede, onafhankelijke statuswaarde die daarmee kan conflicteren.
- **FR-007**: Het detailvenster van een kaart MUST geen deadline-veld meer tonen.
- **FR-008**: De status MUST zichtbaar zijn in het kolomhoofd van het bord en van het command center, in gewone taal met de labels uit FR-003; op de kaart zelf (tegel en detailvenster) staat geen status.
- **FR-009**: Kaartweergaven op het bord en in het command center MUST geen deadline en geen status op de kaart tonen.
- **FR-010**: Het snel vastleggen van een kaart MUST niet meer om een deadline vragen.
- **FR-011**: Een nieuwe kaart MUST automatisch de status krijgen van de kolom waarin hij wordt aangemaakt.
- **FR-012**: Het verplaatsen van een kaart naar een andere kolom MUST de status van die kaart direct meewijzigen, zowel op het bord als in het command center.
- **FR-013**: Het kanban-overzicht op het command center MUST dezelfde vier kolommen en statussen tonen als het bord.
- **FR-014**: De bestaande Done-regel MUST behouden blijven: een kaart die naar Done gaat, verliest zijn ster.
- **FR-015**: De Done-kolom MUST standaard ingeklapt starten; de Waiting-kolom MUST standaard uitgeklapt starten.
- **FR-016**: De status MUST na herladen van de pagina en na opnieuw openen van het bord dezelfde zijn; de wijziging MUST bewaard blijven.
- **FR-017**: Bij een mislukte verplaatsing MUST de kaart in de oorspronkelijke kolom met de oorspronkelijke status blijven staan, met een foutmelding voor de gebruiker.
- **FR-018**: Deadline MUST uit alle kaartweergaven en kaartformulieren verdwijnen; bestaande deadline-waarden in de opslag blijven bewaard en zijn alleen niet meer zichtbaar of bewerkbaar.
- **FR-019**: De status MUST uitsluitend een weergave zijn van de kolom waarin de kaart ligt; de status is niet los te kiezen en verandert alleen door de kaart naar een andere kolom te verplaatsen.
- **FR-020**: Bestaande gegevens MUST behouden blijven: geen kaart, subtaak, ster of bord mag verdwijnen door deze wijziging.
- **FR-021**: De toegangsregels MUST ongewijzigd blijven: gebruikers zien en wijzigen alleen hun eigen borden en kaarten.

### Key Entities

- **Bord**: een verzameling kolommen van één gebruiker, met een naam en een onderlinge volgorde.
- **Kolom**: een van de vier vaste posities op een bord, met een vaste naam, een vaste volgorde en een vaste status.
- **Status**: de toestand van een kaart in gewone taal (Nog te doen, Onderhanden, Wachten op reactie, Gedaan), bepaald door de kolom van de kaart.
- **Kaart**: een taak op een bord, met titel, omschrijving, link, ster en de status die bij zijn kolom hoort. Deadline is geen eigenschap van een kaart meer.
- **Subtaak**: een kaart die onder een moederkaart hangt en de status van zijn eigen kolom volgt.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% van de borden, bestaand en nieuw, toont exact vier kolommen in de volgorde Backlog, Doing, Waiting, Done.
- **SC-002**: Na de wijziging staat 100% van de bestaande kaarten nog in dezelfde kolom als voorheen en is het aantal kaarten per bord gelijk aan ervoor.
- **SC-003**: Een gebruiker kan een kaart naar Waiting verplaatsen en ziet die kaart binnen 2 seconden in de kolom met status "Wachten op reactie" staan, zonder de pagina te vernieuwen.
- **SC-004**: Na herladen van de pagina staat 100% van de kaarten nog in de kolom met de bijbehorende status.
- **SC-005**: In geen enkele kaartweergave of kaartformulier is nog een deadline-veld of deadline-datum te vinden.
- **SC-006**: De status van dezelfde kaart is op het bord en in het command center in 100% van de gevallen identiek.
- **SC-007**: Een nieuwe kaart aanmaken kost niet meer handelingen dan voorheen; de status hoeft niet apart gekozen te worden.
- **SC-008**: Er verdwijnen geen kaarten, subtaken, sterren of borden door de wijziging (0 verlies).

## Assumptions

- De vier kolommen zijn voor alle gebruikers en alle borden identiek; er is geen behoefte aan borden met een afwijkende kolomset.
- De statussen zijn de door de gebruiker opgegeven Nederlandse labels en worden niet vertaald of uitgebreid.
- De bestaande Done-regel (ster uit bij Done) blijft ongewijzigd van kracht.
- De Done-kolom blijft standaard ingeklapt; de nieuwe Waiting-kolom gedraagt zich als Backlog en Doing (uitgeklapt).
- Deadline is geen gegeven dat de gebruiker nog wil bijhouden; de functionaliteit vervalt in plaats van dat er een vervangende datumfunctie komt.
- De bestaande kolomstructuur zonder kolombeheer blijft leidend; deze feature voegt geen kolombeheer toe.
- De bestaande toegangsregels per gebruiker blijven gelden en worden niet aangepast.
