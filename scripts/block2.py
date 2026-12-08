import sys; sys.path.insert(0,'.')
from gen import *
R=[]
# 12
R.append(make(12,name="Veganes Gemüse-Kokos-Curry",ing_drop=("350 ml Wasser",),ing_add=("50 g Wasser (für die Gemüsebrühe)","300 g Wasser (für den Reis)"),steps=[
"Wasser im Wasserkocher erhitzen. Paprika halbieren, entkernen und in Streifen schneiden. Enden der Buschbohnen abschneiden und die Bohnen quer halbieren. Zucchini in ca. 1,5 cm große Würfel schneiden. Grünen und weißen Teil der Frühlingszwiebeln getrennt in dünne Ringe schneiden. Ingwer schälen und in Stücke schneiden. Mit 50 g heißem Wasser und Gemüsebrühpulver eine Gemüsebrühe zubereiten.",
"Ingwer in den Mixtopf geben, {3 Sek./Stufe 8} zerkleinern und mit dem Spatel nach unten schieben. Öl und weiße Frühlingszwiebelringe zugeben und {3 Min./120°C/Stufe 1} andünsten. Tomatenmark und „Hello Curry“ zugeben und {1 Min./120°C/Stufe 1} mitdünsten.",
"Kokosmilch und Gemüsebrühe in den Mixtopf geben. Paprikastreifen, Buschbohnen und Zucchiniwürfel zugeben und {18 Min./100°C/Linkslauf/Stufe 1} garen.",
"Außerhalb des Thermomix: Währenddessen 300 g heißes Wasser in einem kleinen Topf salzen, Reis einrühren, aufkochen und zugedeckt bei niedriger Hitze 10 Min. köcheln, dann 10 Min. abgedeckt ruhen lassen. Cashewkerne in einer Pfanne ohne Fett 1–2 Min. rösten, herausnehmen und grob hacken.",
"Limette halbieren. Curry mit Sojasoße, Limettensaft nach Geschmack, Salz und Pfeffer abschmecken. Reis mit einer Gabel auflockern, auf Teller verteilen und das Curry darauf anrichten. Mit dem grünen Teil der Frühlingszwiebeln und den Cashews bestreuen."]))
# 13 auto
R.append(make(13,name="Bohnenpfanne mit Tortilla-Crunch",ing_drop=("300 ml Wasser",),ing_add=("1200 g Wasser (zum Dampfgaren)",),outside=(3,)))
# 14 auto
R.append(make(14,name="Köttbullar! Schwedische Hackbällchen",time=2400,outside=(5,)))
# 15
R.append(make(15,name="Tom Kha Gai! Thailändische Kokossuppe",time=2400,ing_drop=("500 ml Wasser",),ing_add=("800 g Wasser (für den Reis im Gareinsatz)","200 g Wasser (für die Suppe)"),steps=[
"Limette in 4 Spalten schneiden. Chili halbieren und in dünne Streifen schneiden (Achtung: scharf! Für weniger Schärfe entkernen). Ingwer schälen und in dünne Scheiben schneiden. Champignons vierteln. Zitronengras mit dem Messerrücken andrücken und quer halbieren. Zwiebel in feine Streifen schneiden. Weißen und grünen Teil der Frühlingszwiebel getrennt in dünne Ringe schneiden. Hähnchenbrustfilets in mundgerechte Stücke schneiden. Tomate halbieren, Strunk entfernen und in 8 Spalten schneiden.",
"Jasminreis im Gareinsatz mit kaltem Wasser spülen, bis das Wasser klar bleibt. 800 g Wasser und etwas Salz in den Mixtopf geben, Gareinsatz einsetzen, Reis hineingeben und {20 Min./100°C/Stufe 1} garen. Gareinsatz herausnehmen, Reis abgedeckt ziehen lassen. Mixtopf leeren und kurz ausspülen.",
"Öl, Zwiebelstreifen, Ingwer und den weißen Teil der Frühlingszwiebel in den Mixtopf geben und {3 Min./120°C/Stufe 1} andünsten. Hähnchenstücke, Champignons und Zitronengras zugeben und {5 Min./120°C/Linkslauf/Stufe 1} anbraten (ohne Messbecher, Gareinsatz als Spritzschutz aufsetzen).",
"Kokosmilch und 200 g Wasser zugeben und {8 Min./100°C/Linkslauf/Stufe 1} köcheln lassen.",
"Saft von 2 Limettenspalten, die Hälfte der Tomatenspalten und die Sojasoße zugeben und mit Salz und Pfeffer abschmecken. Zitronengras entfernen. Suppe auf tiefe Teller verteilen und mit grünen Frühlingszwiebelringen, restlichen Tomatenspalten und Chilistreifen bestreuen. Reis in kleinen Schüsseln und die restlichen Limettenspalten dazu servieren."]))
# 16 auto
R.append(make(16,name="Mediterrane Ravioli mit Kräuter-Käse-Bröseln",ing_add=("40 g Wasser",),time=1800,outside=(4,)))
# 17 auto + handwritten note
r17=make(17,name="Asiatisches Rinderhackfleisch mit Pak Choi",ing_drop=("450 ml Wasser",),ing_add=("150 g Wasser (für die Soße)","1200 g Wasser (zum Dampfgaren)"),outside=(4,),note="Hinweis von der Karte: Limettenabrieb im Reis nur sparsam verwenden (war zu viel).")
for s in r17['payload']['instructions']:
    s['text']=s['text'].replace("0,5 EL Limettenabrieb zum Reis geben","nur etwas Limettenabrieb (ca. 1/4 EL, sonst zu viel) zum Reis geben")
R.append(r17)
# 18
R.append(make(18,name="Hähnchen mit Aprikosen-Curry-Soße",time=2400,ing_drop=("450 ml Wasser",),ing_add=("800 g Wasser (für den Reis im Gareinsatz)","150 g Wasser (für die Soße)"),steps=[
"Backofen auf 220 °C Ober-/Unterhitze (200 °C Umluft) vorheizen. Karotten schälen, quer halbieren und längs in Stifte schneiden. Auf einem mit Backpapier belegten Backblech verteilen (Platz für das Hähnchen lassen), mit 1 EL Öl, „Hello Paprika“, Salz und Pfeffer vermengen und 20–25 Min. im Ofen backen.",
"Wildreis-Mischung im Gareinsatz mit kaltem Wasser spülen. 800 g Wasser und etwas Salz in den Mixtopf geben, Gareinsatz einsetzen, Reis hineingeben und {20 Min./100°C/Stufe 1} garen.",
"Außerhalb des Thermomix: Währenddessen Hähnchenbrustfilets mit Salz und Pfeffer würzen. In einer großen Pfanne 1 EL Öl stark erhitzen und das Hähnchen auf jeder Seite 2 Min. goldbraun anbraten. In den letzten 10 Min. der Karottengarzeit zu den Karotten auf das Backblech geben und fertig backen, bis das Fleisch innen nicht mehr rosa ist.",
"Gareinsatz mit dem Spatel herausnehmen und den Reis abgedeckt ziehen lassen. Mixtopf leeren und ausspülen. Schalotte und Knoblauch abziehen, in den Mixtopf geben, {3 Sek./Stufe 5} zerkleinern und mit dem Spatel nach unten schieben. 1 EL Öl zugeben und {2 Min./120°C/Stufe 1} andünsten.",
"Getrocknete Aprikosen fein würfeln und mit 150 g Wasser, Hühnerbrühe, Aprikosenchutney, „Hello Curry“, der Hälfte der Butter, Salz und Pfeffer in den Mixtopf geben und {6 Min./100°C/Stufe 2} einköcheln lassen (ohne Messbecher, Gareinsatz als Spritzschutz aufsetzen). Petersilie fein hacken.",
"Wildreis mit einer Gabel auflockern und die restliche Butter unterheben. Reis auf Teller verteilen, Karotten und Hähnchen dazu anrichten, mit Petersilie toppen und mit der Aprikosen-Curry-Soße servieren."]))
# 19
R.append(make(19,name="Mexican Bake mit würzigem Hähnchen",note="Kaum Thermomix-Schritte.",steps=[
"Backofen auf 220 °C Ober-/Unterhitze (200 °C Umluft) vorheizen. Limette in 6 Spalten schneiden. Schwarze Bohnen und Mais in einem Sieb abgießen und kalt abspülen, bis das Wasser klar läuft.",
"In einer Auflaufform stückige Tomaten, schwarze Bohnen, Mais, Saft von 2 Limettenspalten und 4 g „Hello Fiesta“ geben, mit Salz und Pfeffer abschmecken und gut vermengen.",
"Hähnchenbrüste mit 0,5 EL Öl, Saft von 2 Limettenspalten, dem Rest „Hello Fiesta“, Salz und Pfeffer würzen, in die Auflaufform geben und vorsichtig mit dem Bohnen-Mais-Mix vermengen.",
"Außerhalb des Thermomix: Auflaufform 15–20 Min. im Ofen backen, bis das Fleisch innen nicht mehr rosa ist.",
"Kurz vor dem Servieren Salatherz halbieren, Strunk entfernen und in 1 cm breite Streifen schneiden. Mayonnaise mit 1 EL Olivenöl, Saft von 1 Limettenspalte, 0,5 TL Zucker, Salz und Pfeffer verrühren und den Salat damit vermengen.",
"Bohnen-Mais-Mix mit Hähnchen, Salat und Tortilla Chips auf Teller verteilen und mit den restlichen Limettenspalten servieren."]))
# 20 auto
R.append(make(20,name="Teriyaki-Hähnchenpfanne mit Pak Choi",ing_drop=("200 ml Wasser",),ing_add=("1 EL Wasser","1200 g Wasser (zum Dampfgaren)"),outside=(5,)))
# 21
R.append(make(21,name="Pasta nach Carbonara Art",steps=[
"Bacon in dünne Streifen schneiden. Brokkoli in mundgerechte Röschen brechen oder schneiden. Kirschtomaten halbieren.",
"Bacon in den Mixtopf geben und {4 Min./120°C/Stufe 1} anbraten (ohne Messbecher, Gareinsatz als Spritzschutz aufsetzen).",
"Sahne, 50 g Wasser, Hühnerbrühpulver und Maisstärke zum Bacon in den Mixtopf geben und {6 Min./100°C/Stufe 2} kochen, bis die Soße leicht andickt. Die Hälfte des Hartkäses, Salz und Pfeffer zugeben und {10 Sek./Stufe 2} unterrühren. Soße in eine Schüssel umfüllen und warm halten.",
"Außerhalb des Thermomix: Reichlich Wasser in einem großen Topf salzen und aufkochen. Linguine und Brokkoliröschen hineingeben und 4–5 Min. bissfest garen. Abgießen.",
"Pasta und Brokkoli mit der Soße vermengen, in tiefen Tellern anrichten und mit Kirschtomaten und dem restlichen Hartkäse toppen."]))
for r in R:
    for s in r['payload']['instructions']:
        s['text']=s['text'].replace(' [und im Varoma-Behälter]','')
emit(R,'block2')
