# Opravy stávajících snímků (provést po `vloz.py`)

| Kde | Co opravit |
|---|---|
| `snimky_k6`, snímek `k6-konec` | nadpis „Zazvonil zvonec a pohádky je konec“ je i v `k9-konec`; po kapitole 6 pohádka pokračuje – dát jiný |
| `snimky_k9`, snímek `k9-konec` | pokud přibudou kapitoly 10–12, konec pohádky přesunout až na poslední |
| `snimky_k6`, `k6-mapa` + scénář | „všech šest kapitol“ – kapitol je víc |
| `k6-prepinace`, `k6-pomlcky` | jsou až za shrnutím; přesunout před `k6-shrnuti` (HTML i JSON) |
| `k7` | chybí snímek shrnutí |
| `k9-shrnuti` | nemá ukázku skutečného výstupu jako ostatní shrnutí |

Po úpravě: `python prezentace/sestav.py`.
