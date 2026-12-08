import sys; sys.path.insert(0,'.')
from gen import *
R=[]
# 2
R.append(make(2,name="Glasnudeln in Miso-Erdnuss-Soße",steps=[
"Wasser im Wasserkocher erhitzen. Knoblauch abziehen, in den Mixtopf geben, {3 Sek./Stufe 5} zerkleinern und in eine kleine Schüssel umfüllen.",
"Erdnüsse in den Mixtopf geben, {2 Sek./Stufe 4} grob hacken und in eine zweite kleine Schüssel umfüllen. Mixtopf leeren.",
"Weißen und grünen Teil der Frühlingszwiebel getrennt in feine Ringe schneiden. Limette vierteln. Champignons in Scheiben schneiden. Spitzpaprika entkernen und in ca. 1 cm dicke Streifen schneiden. Brokkoli in mundgerechte Röschen teilen. Glasnudeln in eine große Schüssel geben, mit dem kochenden Wasser übergießen und 5–6 Min. einweichen. Danach in ein Sieb abgießen, kurz kalt abspülen und abtropfen lassen.",
"Erdnussbutter, Miso-Paste, Saft von 2 Limettenspalten, 100 g Wasser, 1 TL Zucker, 1 TL Essig und etwas Pfeffer in den Mixtopf geben und {3 Min./100°C/Stufe 2} einköcheln lassen (ohne Messbecher, Gareinsatz als Spritzschutz aufsetzen). In ein Gefäß umfüllen und warm halten.",
"Außerhalb des Thermomix: In einer großen Pfanne 0,5 EL Öl erhitzen. Sesam, gehackte Erdnüsse, Chiliflocken, die Hälfte des Knoblauchs, 0,5 TL Zucker, Salz und Pfeffer zugeben und unter ständigem Rühren 2–3 Min. anbraten. Das Sesam-Knusper in eine kleine Schüssel umfüllen.",
"Außerhalb des Thermomix: In derselben Pfanne 1 EL Öl erhitzen. Brokkoli, restlichen Knoblauch, weiße Frühlingszwiebelringe und etwas Chiliflocken 5–6 Min. farblos anbraten. Mit 100 ml heißem Wasser ablöschen und 2–3 Min. weitergaren. Spitzpaprika und Champignons zugeben und weitere 3–4 Min. anbraten.",
"Soße und Glasnudeln zum Gemüse in die Pfanne geben und vermengen. Auf Tellern verteilen, mit dem grünen Teil der Frühlingszwiebel und dem Sesam-Knusper garnieren und mit den restlichen Limettenspalten servieren."]))
# 3
R.append(make(3,name="Teriyaki-Hähnchenbrust mit Edamame",ing=[
"150 g Basmatireis","300 g Karotten-Brokkoli-Babymais-Buschbohnen-Mix","1 Knoblauchzehe","50 g Teriyakisoße","50 g Edamame","1 Avocado","1 Frühlingszwiebel","250 g Hähnchenbrustfilet","1 EL Öl","1000 g Wasser (für den Reis im Gareinsatz)","Salz","Pfeffer"],steps=[
"Basmatireis in den Gareinsatz geben und mit kaltem Wasser spülen. 1000 g Wasser und etwas Salz in den Mixtopf geben, Gareinsatz einsetzen. Gemüse-Mix und Edamame in den Varoma-Behälter geben und salzen. Varoma verschließen, aufsetzen und {20 Min./Varoma/Stufe 1} garen.",
"Währenddessen Hähnchenbrustfilet in dünne Streifen schneiden, salzen und pfeffern. Knoblauch abziehen. Frühlingszwiebel in feine Ringe schneiden. Avocado halbieren, Kern entfernen, Fruchtfleisch herauslösen und in Streifen schneiden.",
"Außerhalb des Thermomix: In einer großen Pfanne 1 EL Öl erhitzen und die Hähnchenstreifen 5–6 Min. rundherum anbraten. Knoblauch dazupressen, Teriyakisoße zugeben und 1–2 Min. einköcheln lassen, bis das Hähnchen glasiert ist.",
"Varoma abnehmen. Gareinsatz mit dem Spatel herausnehmen und Reis mit einer Gabel auflockern. Reis auf Teller verteilen, Gemüse und Edamame dazugeben, Teriyaki-Hähnchen und Avocadostreifen darauf anrichten und mit den Frühlingszwiebelringen bestreuen."],note="Die Schritte stammen nicht von der HelloFresh-Seite, sondern sind aus den Zutaten abgeleitet."))
# 4 auto
R.append(make(4,name="Käsige Hackbällchen mit Rahmchampignons",ing_add=("500 g Wasser (zum Dampfgaren)",),outside=(4,)))
# 5
R.append(make(5,name="Hackbällchen in Senfsoße",ing_drop=("350 ml Wasser",),ing_add=("800 g Wasser (für den Reis im Gareinsatz)","50 g Wasser (für die Soße)"),steps=[
"Zwiebel abziehen, halbieren, in den Mixtopf geben, {5 Sek./Stufe 5} zerkleinern und in eine große Schüssel umfüllen. Petersilie in den Mixtopf geben, {3 Sek./Stufe 7} hacken und zur Zwiebel geben. Mixtopf leeren und ausspülen.",
"Porree längs halbieren, gründlich waschen und nur den weißen und hellgrünen Teil in feine Streifen schneiden. Karotte schälen und grob raspeln. Basmatireis im Gareinsatz mit kaltem Wasser spülen. 800 g Wasser und etwas Salz in den Mixtopf geben, Gareinsatz einsetzen, Reis hineingeben, Porree und Karottenraspel darauf verteilen und {20 Min./100°C/Stufe 1} garen.",
"Währenddessen Hackfleisch, Semmelbrösel, mittelscharfen Senf, Salz und Pfeffer zu Zwiebel und Petersilie in die Schüssel geben, gut mit den Händen vermengen und daraus ca. 12 Bällchen formen. Schnittlauch in feine Röllchen schneiden.",
"Außerhalb des Thermomix: In einer großen Pfanne 1 EL Öl bei hoher Hitze erhitzen und die Hackbällchen 2–3 Min. rundherum scharf anbraten.",
"Gareinsatz mit dem Spatel herausnehmen und Reis abgedeckt ziehen lassen. Mixtopf leeren und spülen. Sahne, 50 g Wasser, Rinderbrühe, körnigen Senf, 1 TL Honig, Salz und Pfeffer in den Mixtopf geben und {3 Min./100°C/Stufe 2} erhitzen.",
"Angebratene Hackbällchen in die Soße geben und {6 Min./90°C/Linkslauf/Stufe 1} gar ziehen lassen. Falls die Soße zu dick wird, einen Schluck Wasser zugeben.",
"Gemüsereis mit einer Gabel auflockern, nach Belieben 0,5 EL Butter unterheben und auf Tellern verteilen. Hackbällchen mit Senfsoße dazu anrichten und mit Schnittlauch bestreuen."]))
# 6
R.append(make(6,name="Mexican Style Beef Pasta!",time=2400,ing_drop=("450 ml Wasser",),ing_add=("1 EL Öl","4 g Rinderbrühpulver","400 g Wasser"),steps=[
"Knoblauch abziehen. Karotte schälen und in grobe Stücke schneiden. Paprika halbieren, entkernen und in grobe Stücke schneiden. Knoblauch, Karotte und Paprika in den Mixtopf geben, {4 Sek./Stufe 4} zerkleinern und mit dem Spatel nach unten schieben. Oregano-Blätter abzupfen und fein hacken.",
"Öl, Rinderhackfleisch, „Hello Fiesta“, „Hello Umami“ und gehackten Oregano zum Gemüse in den Mixtopf geben und {6 Min./120°C/Stufe 1} anbraten (ohne Messbecher, Gareinsatz als Spritzschutz aufsetzen).",
"Kirschtomaten (Dose), 400 g Wasser, Rinderbrühpulver, 1 TL Zucker, Salz und Pfeffer in den Mixtopf geben. Fusilli dazugeben und mit dem Spatel unterrühren. {22 Min./100°C/Linkslauf/Stufe 1} garen. Nach der Hälfte der Zeit einmal mit dem Spatel umrühren, damit die Nudeln nicht am Boden kleben.",
"Petersilie abzupfen und fein hacken. Pasta mit Salz und Pfeffer abschmecken, auf Tellern verteilen und mit geriebenem Hartkäse und Petersilie garnieren."]))
# 7 auto
R.append(make(7,name="Paprika-Rinderhack-Pfanne",ing_drop=("350 ml Wasser",),ing_add=("1200 g Wasser (zum Dampfgaren)","50 g Wasser (für die Soße)"),outside=(3,)))
# 8
R.append(make(8,name="Hähnchen „Katsu“ mit Karottenreis",ing_drop=("400 ml Wasser",),ing_add=("700 g Wasser (für den Reis im Gareinsatz)","100 g Wasser (für die Soße)"),steps=[
"Backofen auf 220 °C Ober-/Unterhitze (200 °C Umluft) vorheizen. Karotte schälen und grob raspeln. Gurke in sehr feine Scheiben schneiden oder hobeln. Chili halbieren, entkernen und in Streifen schneiden (Achtung: scharf!). Limette vierteln.",
"700 g Wasser und 0,25 TL Salz in den Mixtopf geben, Gareinsatz einsetzen, Jasminreis und Karottenraspel hineingeben und {20 Min./100°C/Stufe 1} garen. Gareinsatz herausnehmen und den Reis abgedeckt ziehen lassen. Mixtopf leeren und kurz ausspülen.",
"Währenddessen 2 EL Mehl auf einen tiefen Teller geben, Pankomehl auf einen zweiten. Hähnchenbrustfilets zuerst im Mehl wenden, dann in einer Schüssel mit der Mayonnaise vermengen und zuletzt rundherum in das Pankomehl drücken.",
"Außerhalb des Thermomix: In einer großen Pfanne 2 EL Öl erhitzen und das panierte Hähnchen ca. 2 Min. je Seite goldbraun braten. Auf ein mit Backpapier belegtes Backblech geben und im Ofen 12–14 Min. backen, bis es innen nicht mehr rosa ist.",
"Teriyakisoße, Pflaumenmus, Saft von 1 Limettenspalte und 100 g Wasser in den Mixtopf geben und {3 Min./100°C/Stufe 1} einköcheln lassen (ohne Messbecher, Gareinsatz als Spritzschutz aufsetzen).",
"Gurkenscheiben mit Sweet-Chili-Soße und Saft aus 2 Limettenspalten mischen, nach Geschmack Chili zugeben. Reis mit einer Gabel auflockern. Hähnchen, Reis, Gurkensalat und Soße auf Tellern anrichten und nach Belieben mit restlichem Chili bestreuen."]))
# 9 auto
R.append(make(9,name="Enchiladas Verdes mit Avocadocrème",outside=(2,3)))
# 10 auto
R.append(make(10,name="Pulled Chicken in creamy Curry",ing_drop=("350 ml Wasser",),ing_add=("1200 g Wasser (zum Dampfgaren)",)))
# 11
R.append(make(11,name="Burritos mit BBQ-Hackfleisch und Käse",steps=[
"Tortillas auf Zimmertemperatur bringen. Schwarze Bohnen in einem Sieb kalt abspülen, bis das Wasser klar läuft, und abtropfen lassen.",
"Außerhalb des Thermomix: 1 EL Öl in einer großen Pfanne erhitzen. Hackfleisch und schwarze Bohnen 2–3 Min. scharf anbraten und dabei das Hackfleisch gut zerkleinern.",
"Außerhalb des Thermomix: Hitze etwas reduzieren, mit der Hälfte der stückigen Tomaten, der BBQ-Soße und „Hello Fiesta“ ablöschen und 6–7 Min. köcheln lassen, bis die Soße sehr dick ist. Mit Salz und Pfeffer abschmecken. In einer kleinen Schüssel Schmand mit Salz und Pfeffer abschmecken.",
"Tortillas nebeneinander auslegen, je einen Klecks Schmand quer in die Mitte geben und Salatmischung darauf verteilen. Hackmischung darübergeben und mit Käse toppen. Seiten der Tortillas links und rechts nach innen klappen, untere Seite über die Füllung schlagen und aufrollen."],note="Kaum Thermomix-Schritte."))
# fixes
for r in R:
    for s in r['payload']['instructions']:
        s['text']=s['text'].replace('Avocadocèeme','Avocadocrème').replace(' [und im Varoma-Behälter]','')
emit(R,'block1')
