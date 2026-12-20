# DIY-kantoorcabine

**R11** beschrijft één bouwvolgorde voor een geïsoleerde werkplek in een droge hal. Bouw de vloer, vier wanden en het dak als zes losse segmenten. Het bureau staat tegen de achterwand. De ingang zit rechtsvoor in de korte zijwand.

[**Projecthandleiding · 36 pagina’s**](R11/Projecthandleiding_Kantoorcabine_R11.pdf) · [**Inkoop en zaaglijsten**](R11/lijsten/) · [**Vijf aftekenmallen**](R11/Aftekenmallen_R11.zip) · [Wijzigingen](CHANGELOG.md)

![Houten raamwerk met de deur rechts en opengewerkte cabine met de maten van R11](R11/overzicht.png)

| Maat | Breedte × diepte × hoogte |
| --- | --- |
| Buiten | 2450 × 1800 × 2613 mm |
| Binnen | 2286 × 1636 × 2446 mm |

De vrije deuropening meet 900 × 2080 mm. De twee voorste deurstijlen rusten direct op het dek. Aan de halzijde verbindt een plaatje van 88 × 210 × 12 mm de stijlen met de vloerrib. De breedte is daar 2462 mm. De doorgang blijft vlak op het dek, dat 88 mm boven de halvloer ligt.

Het raamwerk bestaat uit vuren van 44 × 70 mm. De vakken krijgen 70 mm steenwol. De binnenzijde krijgt één laag OSB van 18 mm op de vloer, 12 mm op de wanden en 9 mm onder het dak. De buitenzijde blijft open. De handleiding bevat het losse deurblad. Hang- en sluitwerk, installaties en inrichting vallen buiten het ontwerp.

## Dak met vijf liggers

De twee plafondplaten van 2440 × 895 mm komen met hun fabriekskanten bij elkaar op de middelste ligger. Zo ontstaan vier even brede vakken. De buitenranden zaten in R10 al vast aan de twee kopregels. Door de naad naar het midden te verplaatsen daalt de grootste hartafstand bij vijf liggers van 602 mm met de oude plaatindeling naar 439 mm. De vrije vakbreedte is 395 mm.

Dat scheelt één balk van 4800 mm en één doos van 200 korte schroeven ten opzichte van R10. Er komt één zaagsnede bij. Zie blad 27–29 voor het losse dak en blad 35 voor het plaatsen en isoleren.

## Voor de bouw

> **R11 is een voorontwerp.** De boorpunten zijn geometrisch gecontroleerd. Laat de constructie, de verbindingen bij de deur, de ondergrond, de stabiliteit en de brandveiligheid beoordelen. Gebruik de cabine met gesloten deur pas als de luchtverversing is geregeld.

1. **Vloer** — Laat de leverancier de vrije langsnaad van de 18 mm TG2-vloerplaten bij maximaal 372 mm hartafstand en de beoogde belasting schriftelijk bevestigen. Controleer de dekmaat van de gekoppelde platen.
2. **Dak** — De vijf liggers lopen met de lange plaatkant mee. Laat vóór inkoop de 9 mm plaat met wol bij 439 mm hartafstand in de zwakke richting beoordelen op blijvende doorbuiging. Laat ook de schroefkoppen, liggers, oplegging en latei toetsen. Het dak blijft onbelast. Regel vooraf een veilig hefplan voor het complete segment.
3. **Inkoop** — Controleer de netto houtmaten, de sterkteklasse en een zaagsnede van 4 mm. De link voor B09 verwijst naar de OSB-catalogus van Bouwcenter Meijer. Controleer 2440 × 1220 × 9 mm met vier rechte kanten.
4. **Mallen** — Print blad 33 op A4 liggend op 100% en meet beide controlelijnen. De 3D-modellen zijn digitaal gecontroleerd. Test een print op resthout. Verwijder de mal vóór het boren.

## Onderbouwing van de plaatindeling

De bevestiging langs de zijkanten helpt aan de uiteinden. Midden in het plafond overspant het OSB de afstand tussen de langsliggers in de zwakkere plaatrichting. De [European Panel Federation](https://europanels.org/wp-content/plugins/ecorefibre-web-native-v3/assets/official-guidebook.pdf) wijst bij plafonds op plaatdikte, richting, bevestiging, gewicht van isolatie en de montagevoorschriften van de fabrikant.

Een eenvoudige vergelijking gebruikt een strook OSB van 9 mm op twee steunlijnen, gelijkmatig belast door de plaat en wol. Met als aannames 620 kg/m³ voor OSB en 35 kg/m³ voor 70 mm wol is de belasting circa 79 N/m². Bij een buigmodulus van 1980 N/mm² dwars op de lange kant en een kruipfactor van 1,5 voor een droog binnenklimaat geeft dit de volgende schattingen.

| Indeling | Grootste hartafstand | Lokale doorbuiging op lange termijn |
| --- | ---: | ---: |
| R10 met zeven liggers | 301 mm | 0,175 mm |
| Vijf liggers met behoud van de volle voorplaat | 602 mm | 2,80 mm |
| R11 met vijf liggers en twee gelijke platen | 439 mm | 0,792 mm |

Deze vergelijking gebruikt de formule voor een vrij opgelegde strook onder gelijkmatig verdeelde belasting, met de initiële doorbuiging vermenigvuldigd met 2,5. De strookberekening laat onder meer de doorbuiging van het hout, plaatselijke krachten bij de schroeven, de belasting tijdens het keren en afwijkingen van het binnenklimaat buiten beschouwing. De werkelijke OSB-plaat en de constructie moeten nog worden getoetst.

Referenties voor de rekenaannames zijn de [voorbeeldverklaring voor OSB 3 van Kronospan](https://www.npi.dk/nordisk-pladeimport/wp-content/uploads/2025/01/DoP_OSB3_eng_2025.pdf#page=2), [Swedish Wood, tabel 9.1](https://www.svenskttra.se/siteassets/5-publikationer/pdfer/sw-design-of-timber-structures-vol2-2022.pdf#page=32) en [ROCKWOOL voor vergelijkbare wol](https://www.rockwool.com/nl/producten/rocksono-base-next/).

## Bestanden van R11

| Bestand | Gebruik |
| --- | --- |
| [Projecthandleiding](R11/Projecthandleiding_Kantoorcabine_R11.pdf) | Indeling, materialen, zaagwerk, montage per segment, boorpunten en controles |
| [Boodschappenlijst](R11/lijsten/BOM.csv) | Aantallen, artikelnummers en links naar Bouwcenter Meijer |
| [Balken](R11/lijsten/Balken.csv) en [platen](R11/lijsten/Platen.csv) | Zaaglijsten per handelsmaat, met de onderdeelcodes van de PDF |
| [Losse STL- en STEP-bestanden](R11/mallen/) | Vijf aftekenhulpen en [printinstructies](R11/mallen/LEESMIJ.txt) |
| [Broncode en controles](R11/broncode/) | Handleiding, mallen en lijsten lokaal genereren en de geometrie toetsen |

Gebruik de bestanden van één revisie bij elkaar. In het [archief van R1 t/m R10](archief/) staan ook eerdere CAD-modellen en werkboeken. Die hebben andere maten of verbindingen.

## Meewerken

Vermeld bij een voorstel of foutmelding de revisie, het bladnummer en de onderdeelcode. Geef aan welke maten je hebt gecontroleerd en of je het onderdeel hebt gemaakt. Het ontwerp en de documentatie zijn met hulp van AI opgesteld.

## Licentie

Voor alle eigen bijdragen in deze repository geldt [Creative Commons Naamsvermelding-GelijkDelen 4.0 Internationaal](https://creativecommons.org/licenses/by-sa/4.0/deed.nl) ([CC BY-SA 4.0](LICENSE)), voor zover daarop rechten rusten die de makers mogen verlenen. Dit omvat de documentatie, tekeningen, lijsten, modellen en scripts. Materiaal van derden blijft onder de eigen voorwaarden vallen.

Vermeld bij delen de maker, de bron en de licentie. Geef wijzigingen aan en deel gepubliceerde bewerkingen onder dezelfde of een compatibele licentie.

> [DIY-kantoorcabine](https://github.com/MisterLdV/DIY-kantoorcabine) van [MisterLdV](https://github.com/MisterLdV) en bijdragers, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
