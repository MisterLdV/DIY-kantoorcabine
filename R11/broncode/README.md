# R11 zelf genereren

De kant-en-klare [PDF](../Projecthandleiding_Kantoorcabine_R11.pdf) en [3D-modellen](../mallen/) zijn direct bruikbaar. De scripts zijn bedoeld voor wie de maatvoering wil controleren of een aanpassing wil uitwerken.

## Starten

Getest met Python 3.12. Open een terminal in de map `R11`. Gebruik bij voorkeur een virtuele Python-omgeving.

```sh
python -m venv .venv
```

Activeer de omgeving met `source .venv/bin/activate` op Linux of macOS, of met `.\.venv\Scripts\Activate.ps1` in PowerShell.

```sh
python -m pip install -r broncode/requirements.txt
python broncode/controle.py
python broncode/lijsten.py
python broncode/mallen.py
```

- De controle leest de gepubliceerde PDF en de projectgegevens. Ze toetst onder andere de laagopbouw bij 1025 schroeven, de zes losse segmenten, de vrije deuropening, de zeven houten dakdelen, de zaagsneden en de kalibratielijnen van de papieren mal.
- De CSV-bestanden komen in `build/lijsten/`. Importeer artikelnummers als tekst om voorloopnullen te behouden. De vloerplaatmaten in de zaaglijst zijn dekkende maten vanaf de gekoppelde zichtvoeg.
- De mallen komen als STEP, STL en ZIP in `build/`. De controle leest de STEP-volumes terug en test of de STL-oppervlakken gesloten zijn. De SVG-weergaven komen ook in `build/`.

## Handleiding opnieuw maken

Bouw het dak in het model met C-H01 links en C-H02 rechts. De werkbanktekeningen op blad 27–29 tonen het omgekeerde dak. Na het keren komt de plaat onder het frame.

Gebruik de statische TTF-versies van [Inter](https://rsms.me/inter/). Zet `Inter-Regular.ttf` en `Inter-Bold.ttf` in `broncode/data/fonts/`, of zet de omgevingsvariabele `INTER_DIR` op die map. Ook de bestandsnamen `Inter_400Regular.ttf` en `Inter_700Bold.ttf` worden ondersteund.

```sh
python broncode/book.py
python broncode/controle.py --build
```

Bekijk de nieuwe PDF in `build/`. De oorspronkelijke bestanden blijven behouden. De PDF gebruikt de vijf meegeleverde SVG's in `broncode/data/`. Als een mal verandert, controleer en vervang dan ook de bijbehorende SVG in die map.

## Projectgegevens

In [cabine.json](data/cabine.json) staan de onderdelen, inkoopgegevens, zaagindeling en schroeflijnen. Alle afmetingen zijn in millimeters. De oorsprong ligt linksvoor onder de vloer. X loopt naar rechts, Y naar achter en Z omhoog. Voor ieder onderdeel zijn `p` de kleinste X-, Y- en Z-coördinaat en `s` de afmetingen langs die assen. H in de wandtekeningen wordt gemeten vanaf de bovenkant van het vloerdek.

[base.py](base.py) berekent de schroeftrajecten. [illustrate.py](illustrate.py) maakt de projecties. [book.py](book.py) bevat de pagina's, teksten, maatlijnen en details. Een maatwijziging werkt niet automatisch door in alle teksten, boorpunten en controles. Controleer die samen voordat je een nieuwe revisie publiceert.

De tests toetsen geometrie en interne samenhang. Draagvermogen, stabiliteit en productgeschiktheid vergen een aparte beoordeling.
