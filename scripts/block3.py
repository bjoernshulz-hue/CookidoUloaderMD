import sys; sys.path.insert(0,'.')
from gen import *
R=[]
# 22 auto
R.append(make(22,name="Burrito-Bowl mit Salsiccia",ing_drop=("300 ml Wasser",),ing_add=("1200 g Wasser (zum Dampfgaren)","2 EL Wasser (für den Salsiccia-Mais)"),outside=(3,)))
# 23
R.append(make(23,name="Hähnchen in Curry-Sahne-Soße",ing_drop=("400 ml Wasser",),ing_add=("1200 g Wasser (zum Dampfgaren)","100 g Wasser (für die Soße)"),note="Hähnchen wird für die Soße in Streifen geschnitten und im Mixtopf gegart.",steps=[
"Enden der Bohnen abschneiden, Bohnen nach Belieben quer halbieren oder ganz lassen. Zwiebel halbieren. Karotte schälen und in grobe Stücke schneiden. Karottenstücke in den Mixtopf geben, {4 Sek./Stufe 5} raspeln und in eine kleine Schüssel umfüllen. Reis im Gareinsatz mit kaltem Wasser spülen und die Karottenraspel daraufgeben.",
"1200 g Wasser und 1 TL Salz in den Mixtopf geben, Gareinsatz mit Reis und Karotte einsetzen. Bohnen in den Varoma-Behälter geben, Varoma aufsetzen und {20 Min./Varoma/Stufe 1} garen.",
"Außerhalb des Thermomix: Währenddessen in einer großen Pfanne ohne Fettzugabe die Mandelblättchen 1–2 Min. rösten, bis sie bräunen, und herausnehmen. In der Pfanne 1 EL Öl erhitzen und die Hähnchenfilets von jeder Seite 2–3 Min. anbraten. Herausnehmen, salzen, pfeffern und in Streifen schneiden.",
"Varoma abnehmen, Bohnen mit 1 TL Butter, Salz und Pfeffer verrühren und warm halten. Gareinsatz mit dem Spatel herausnehmen und den Reis abgedeckt ziehen lassen. Mixtopf leeren und ausspülen.",
"Zwiebelhälften in den Mixtopf geben, {3 Sek./Stufe 5} zerkleinern und mit dem Spatel nach unten schieben. 1 EL Öl zugeben und {3 Min./120°C/Stufe 1} andünsten. Die Hälfte vom Tomatenmark zugeben und {1 Min./120°C/Stufe 1} anrösten.",
"Kochsahne, 100 g Wasser, Hühnerbrühe, „Hello Curry“, Salz und Pfeffer zugeben und {3 Min./100°C/Linkslauf/Stufe 1} aufkochen. Hähnchenstreifen zugeben und {6 Min./100°C/Linkslauf/Stufe 1} garen, bis das Fleisch innen nicht mehr rosa ist.",
"Reis mit einer Gabel auflockern und auf Teller verteilen. Bohnen und Hähnchen mit der Currysoße daneben anrichten und mit Mandelblättchen bestreuen."]))
# 24 auto
R.append(make(24,name="„Katsu“ Bowl! mit panierten Garnelen",ing_add=("1200 g Wasser (zum Dampfgaren)","75 ml Wasser (für den Panierteig)"),outside=(4,5)))
# 25
R.append(make(25,name="Cremige Mini-Knödel-Pfanne mit Spinat & Haselnüssen",ing_add=("50 g Wasser",),note="Thermomix nur für die Gemüsesoße, Klöße werden in der Pfanne angebraten.",steps=[
"Zwiebel abziehen und vierteln. Karotten schälen, längs halbieren und schräg in feine Halbmonde schneiden. Porree halbieren und in feine Streifen schneiden. Zwiebelviertel in den Mixtopf geben, {3 Sek./Stufe 5} zerkleinern und mit dem Spatel nach unten schieben. 1 EL Öl zugeben und {3 Min./120°C/Stufe 1} andünsten.",
"Karotten und Porree zugeben und {5 Min./100°C/Linkslauf/Stufe 1} garen.",
"Babyspinat, Kochsahne, 50 g Wasser, Gemüsebrühpulver, „Hello Muskat“, Salz und Pfeffer zugeben und {10 Min./100°C/Linkslauf/Stufe 1} köcheln lassen (Spinat nach und nach unterheben, falls der Mixtopf sehr voll ist).",
"Außerhalb des Thermomix: Währenddessen Haselnüsse in einer großen Pfanne ohne Fettzugabe 1–2 Min. anrösten, bis die Häutchen abplatzen, herausnehmen und abkühlen lassen. In derselben Pfanne 1 EL Öl erhitzen und die Miniklöße 10 Min. anbraten.",
"Schnittlauch in feine Röllchen schneiden, Petersilienblätter fein hacken. Haselnüsse fein hacken. Petersilie und die Hälfte vom würzigen Reibekäse zur Soße in den Mixtopf geben, {1 Min./100°C/Linkslauf/Stufe 1} verrühren und mit Salz und Pfeffer abschmecken.",
"Außerhalb des Thermomix: Soße zu den Miniklößen in die Pfanne geben, mit dem restlichen Käse bestreuen, Deckel aufsetzen und 3–5 Min. leicht köcheln lassen, bis der Käse schmilzt. Auf Teller verteilen und mit Schnittlauchröllchen und gehackten Haselnüssen bestreuen."]))
# 26 auto
R.append(make(26,name="Karibischer Süßkartoffeleintopf mit Banana Pancakes",ing_drop=("150 ml Wasser",),ing_add=("150 g Wasser",),outside=(5,)))
# 27
R.append(make(27,name="American Bowl! mit Hähnchen und Avocado",note="Kaum Thermomix-Schritte (nur das Dressing).",steps=[
"Knoblauchzehe abziehen. Avocado halbieren, entkernen, Fruchtfleisch mit einem Löffel herauslösen und quer in dünne Scheiben schneiden.",
"Knoblauch in den Mixtopf geben, {3 Sek./Stufe 5} zerkleinern und mit dem Spatel nach unten schieben. Joghurt, Mayonnaise, 1 EL Olivenöl und 1 EL Essig zugeben und {10 Sek./Stufe 3} verrühren. Mit Salz und Pfeffer abschmecken und in eine große Schüssel umfüllen.",
"Salatherz halbieren, Strunk entfernen und Salatblätter in Streifen schneiden. Tomaten halbieren, Strunk entfernen und die Hälften in je 4 Spalten schneiden. Mais durch ein Sieb abgießen. Salatstreifen, Tomaten und Mais in die Schüssel mit dem Dressing geben, mischen und mit Salz und Pfeffer abschmecken.",
"Hähnchenfleisch in 2 cm breite Streifen schneiden und in einer Schüssel mit „Hello Paprika“, Salz und Pfeffer mischen.",
"Außerhalb des Thermomix: In einer großen Pfanne 1 EL Öl erhitzen und das Hähnchenfleisch 4–6 Min. braten, bis es außen gebräunt und innen nicht mehr rosa ist. Mit Salz und Pfeffer würzen.",
"Salat in Schüsseln verteilen, Avocado und Hähnchenfleisch darauf anrichten und mit Hartkäse toppen."]))
# 28
R.append(make(28,name="Selbst gemachte Hähnchen-Nuggets",ing_add=("125 g Wasser (Nudelkochwasser)",),note="Thermomix nur für die Curry-Lauch-Soße; Pasta und Nuggets außerhalb.",steps=[
"Außerhalb des Thermomix: Wasser im Wasserkocher erhitzen, einen großen Topf mit heißem Wasser füllen, salzen und aufkochen. Penne darin 10–11 Min. bissfest garen, durch ein Sieb abgießen und dabei 125 g Kochwasser auffangen.",
"Währenddessen Hähnchenbrust in kleine Stücke schneiden und in einer großen Schüssel mit Senf, 1 EL Kochsahne, Salz und Pfeffer vermengen. Die Hälfte vom Pankomehl in eine zweite große Schüssel geben und die Hähnchenstücke portionsweise hineingeben. Jedes Mal die Schüssel etwas durchschütteln, sodass die Stücke von allen Seiten gut bedeckt sind. Panierte Stücke auf einem Teller beiseitestellen.",
"Den halben Porree längs halbieren und quer in feine Streifen schneiden. Weißen und grünen Teil der Frühlingszwiebel getrennt voneinander in feine Ringe schneiden. Porree, weiße Frühlingszwiebelringe und 1 EL Butter in den Mixtopf geben und {3 Min./120°C/Stufe 1} farblos anschwitzen.",
"125 g Pastakochwasser, Gemüsebrühe und „Hello Curry“ zugeben und {3 Min./100°C/Linkslauf/Stufe 1} einköcheln lassen. Restliche Kochsahne zugeben und {2 Min./100°C/Linkslauf/Stufe 1} köcheln lassen. Geriebenen Hartkäse zugeben, {10 Sek./Linkslauf/Stufe 1} unterrühren und mit Salz und Pfeffer abschmecken. Soße zur Pasta in den Topf geben und vermengen.",
"Außerhalb des Thermomix: In einer großen Pfanne 3 EL Öl erhitzen. Hähnchen-Nuggets darin portionsweise unter Wenden 5–7 Min. anbraten, bis sie goldbraun und durchgegart sind (innen nicht mehr rosa).",
"Pasta auf tiefen Tellern anrichten, mit dem grünen Teil der Frühlingszwiebel garnieren und mit den Hähnchen-Nuggets servieren."]))
# 29
R.append(make(29,name="Hähnchen unter Senfbrösel-Haube",ing_add=("1 TL Öl (für die Soße im Thermomix)",),note="Thermomix nur für den Rahmspinat.",steps=[
"Außerhalb des Thermomix: Backofen auf 220 °C Ober-/Unterhitze (200 °C Umluft) vorheizen. 2 EL Butter auf Zimmertemperatur bringen. Ungeschälte, gewaschene Kartoffeln längs vierteln, auf einem mit Backpapier belegten Backblech verteilen, mit 1 EL Öl beträufeln, mit Salz und Pfeffer würzen und 25–30 Min. im Ofen goldbraun backen. Karotten schälen, quer halbieren und längs zu Stiften vierteln. Karottenstifte in den letzten 18–20 Min. zu den Kartoffeln auf das Backblech legen und mitbacken.",
"Schalotte und Knoblauch abziehen, in den Mixtopf geben, {3 Sek./Stufe 5} zerkleinern und mit dem Spatel nach unten schieben. In einer kleinen Schüssel Pankomehl, weiche Butter und Senf miteinander verkneten.",
"Außerhalb des Thermomix: In einer großen Pfanne 1 EL Öl erhitzen und die Hähnchenbrustfilets darin 3–4 Min. je Seite anbraten. Hähnchenbrüste in eine Auflaufform geben, mit den Senfbröseln toppen und leicht andrücken. Auflaufform in den letzten 12–14 Min. der Gemüse-Backzeit mit in den Ofen geben, bis das Fleisch innen nicht mehr rosa ist.",
"1 TL Öl zu Schalotte und Knoblauch in den Mixtopf geben und {2 Min./120°C/Stufe 1} andünsten. Kochsahne, 50 g Wasser und Hühnerbrühe zugeben und {3 Min./100°C/Linkslauf/Stufe 1} aufkochen.",
"Babyspinat zugeben und {2 Min./100°C/Linkslauf/Stufe 1} mitköcheln lassen. Rahmspinat mit Salz und Pfeffer abschmecken.",
"Hähnchenbrust vorsichtig auf Teller umsetzen. Ofengemüse und Rahmspinat dazu anrichten."],ing_drop=("50 ml Wasser",)))
# 30
R.append(make(30,name="Cheesy Smashed Potatoes mit steirischem Salat",ing_add=("1000 g Wasser (zum Dampfgaren)",),note="Thermomix nur zum Dampfgaren der Kartoffeln und für die Petersilie. Garzeit im Varoma unsicher, bitte Garprobe machen.",steps=[
"Außerhalb des Thermomix: Backofen auf 220 °C Ober-/Unterhitze (200 °C Umluft) vorheizen.",
"Petersilienblätter in den Mixtopf geben, {3 Sek./Stufe 7} zerkleinern und in eine kleine Schüssel umfüllen. 1000 g Wasser und 1 TL Salz in den Mixtopf geben. Gewaschene Kartoffeln längs halbieren und in den Varoma-Behälter geben. Varoma verschließen, aufsetzen und {30 Min./Varoma/Stufe 1} garen. Garprobe: Mit einem kleinen Messer in eine Kartoffel stechen; fällt sie vom Messer, ist sie gar, sonst nach Bedarf verlängern.",
"Währenddessen Radieschen vierteln. Enden der Gurke entfernen, Gurke halbieren und mit einem Löffel entkernen. Gurkenhälften in 0,5 cm dicke Halbmonde schneiden. In einer großen Schüssel 1 EL Essig, 1 TL Honig, 1 TL Senf und das Kürbiskernöl zu einem Dressing verrühren und mit Salz und Pfeffer abschmecken. Gurke und Radieschen zugeben, vermengen und beiseitestellen.",
"Schnittlauch in feine Röllchen schneiden. In einer kleinen Schüssel Schmand, Petersilie, Schnittlauch und Worcester Sauce verrühren, mit Salz und Pfeffer abschmecken und beiseitestellen. Weißen und grünen Teil der Frühlingszwiebel getrennt voneinander in feine Ringe schneiden. In einer zweiten kleinen Schüssel Käse-Mix mit „Hello Patatas“ und dem weißen Teil der Frühlingszwiebel vermengen.",
"Außerhalb des Thermomix: Gegarte Kartoffeln auf einem mit Backpapier belegten Backblech verteilen und jede Kartoffel so zerdrücken, dass sie aufplatzt und ca. 2 cm flach ist (z. B. mit einem kleinen Topfdeckel). Kürbiskerne in einem Häufchen mit aufs Backblech geben. Kartoffeln mit reichlich Käse-Mix belegen und im vorgeheizten Ofen 5–8 Min. backen, bis der Käse zerlaufen ist. Feldsalat zu Gurken und Radieschen in die große Schüssel geben, vermengen und mit Salz abschmecken.",
"Salat und Kartoffeln auf Teller verteilen. Kartoffeln mit dem grünen Teil der Frühlingszwiebel toppen und Kürbiskerne auf dem Salat verteilen. Dip zu den Kartoffeln reichen."]))
# 31 auto
R.append(make(31,name="Vegane Boulette mit cremiger Zwiebelsoße",ing_drop=("50 ml Wasser",),ing_add=("50 g Wasser (für die Soße)","500 g Wasser (zum Dampfgaren)"),outside=(3,4)))
for r in R:
    for s in r['payload']['instructions']:
        s['text']=s['text'].replace(' [und im Varoma-Behälter]','').replace('Varoma, aufsetzen','Varoma aufsetzen')
emit(R,'block3')
