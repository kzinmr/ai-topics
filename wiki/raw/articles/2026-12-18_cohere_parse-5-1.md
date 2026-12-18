---
title: "Parse 5.1: Präzise Dokumentenanalyse für Unternehmen"
source: "Cohere Blog"
url: "https://cohere.com/de/blog/parse-5-1"
scraped: "2026-12-18T06:00:11.537339+00:00"
lastmod: "2026-12-16"
type: "sitemap"
---

# Parse 5.1: Präzise Dokumentenanalyse für Unternehmen

**Source**: [https://cohere.com/de/blog/parse-5-1](https://cohere.com/de/blog/parse-5-1)

Key takeaways
Führende Genauigkeit unter spezialisierten Parsern.
Parse 5.1 ist der am besten bewertete spezialisierte Dokumenten-Parser in unseren Tests – über 12 Benchmarks hinweg, darunter neun öffentliche Datensätze. Er übertrifft dabei Lösungen wie Mistral OCR 4.1 sowie Angebote von Cloud-Giganten wie Google Cloud Document AI und Azure Document Intelligence.
Breitere Sprachunterstützung.
Parse 5.1 erweitert die Unterstützung von 9 auf 80 Sprachen und deckt damit eine größere Vielfalt an Schriften und Schriftsystemen ab. Zu den neu unterstützten Sprachen gehören Chinesisch, Hindi, Russisch, Niederländisch, Polnisch, Türkisch, Indonesisch, Vietnamesisch, Hebräisch, Persisch, Thai und Griechisch.
Bessere Leistung bei komplexen Dokumenten.
Verbesserte Analyse von Tabellen, Scans und fotografierten Dokumenten.
Schnellere Verarbeitung großer Dokumentenmengen.
Parse 5.1 verarbeitet Dokumente mehrere Male schneller als Parse 5.0 und übertrifft zudem alle getesteten Open-Weight-Modelle, die in puncto Genauigkeit mit ihm konkurrieren.
Spitzengenauigkeit zum geringeren Preis.
Mit Kosten von 1,00 $ pro 1.000 Seiten ist Parse 5.1 genauer als konkurrierende spezialisierte Parser zum gleichen oder sogar niedrigeren Preis und erreicht dabei nahezu die Genauigkeit von Claude Opus 5.5 – und das bei einem Bruchteil der Kosten.
Einleitung
Parse 5.1 ist die neueste Version von Cohere Parse, unserem Modell zur Dokumentenanalyse. Es liest Seitenbilder präzise aus – von Verträgen und Einreichungsunterlagen bis hin zu Scans und Smartphone-Fotos – und wandelt diese in sauberes Markdown für die Suche, RAG und KI-Agenten um.
Diese Version basiert auf dem Feedback von Parse 5.0-Kunden, erweitert die Sprachunterstützung, verbessert die Genauigkeit bei komplexen und qualitativ minderwertigen Dokumenten und senkt die Kosten für die Verarbeitung großer Dokumentenmengen. Die Preise für die Cohere API liegen nun bei 1,00 $ pro 1.000 Seiten. Parse ist zudem weiterhin verfügbar auf
Model Vault
,
Microsoft Foundry
und
Amazon SageMaker
, sowie für private oder lokale Bereitstellungen.
Führende Genauigkeit unter spezialisierten Dokumenten-Parsing-Tools
In 12 Benchmarks, darunter neun öffentliche Datensätze, erreicht Parse 5.1 einen Durchschnittswert von 78,5 und liegt damit an der Spitze der von uns getesteten spezialisierten Parser. Dies stellt eine Verbesserung von mehr als neun Punkten gegenüber Parse 5.0 dar.
In unserem Evaluierungsset liegt Parse 5.1 nur hinter Claude Opus 5.5 und schneidet besser ab als Gemini 3.8 Flash sowie Dokumentendienste von Hyperscalern wie Google Cloud Document AI (+3,3 Punkte), Azure Document Intelligence (+8,9 Punkte) und Amazon Textract (+18,3 Punkte), die pro Seite für die Tabellenanalyse das Zehnfache oder mehr berechnen.
Abbildung 1. Durchschnittswert über 12 Benchmarks, einschließlich neun öffentlicher Datensätze.
Mittelwert der jeweiligen Hauptbewertung jedes Benchmarks auf einer Skala von 100. Die neun öffentlichen Benchmarks sind
ParseBench 2
,
OmniDocBench
,
PureDocBench
,
Real5-OmniDocBench
,
CHAOS-Bench
,
olmOCR-Bench
,
fr-bench-pdf2md
,
MDPBench
und
Omni Parse Bench
. Die anderen drei sind Coheres interne Evaluierungssets: MultilingualPDFs für Text und Tabellen, die 47 Sprachen abdecken, sowie ein Set aus japanischen, koreanischen und arabischen Finanzdokumenten. Jeder öffentliche Benchmark wird anhand einer Stichprobe von etwa 400 Seiten bewertet; diese Werte korrelieren mit den Ergebnissen des vollständigen Benchmarks mit einem Korrelationskoeffizienten von 0,99. Die Ranglisten im Text vergleichen alle 33 getesteten Systeme, einschließlich spezialisierter Parser, Open-Weight-Modelle und State-of-the-Art-Modelle.
Ausgabequalität für KI-Agenten
ParseBench 2, entwickelt von LlamaIndex, bewertet, wie gut die Parsing-Ergebnisse nachgelagerte Agent-Workflows unterstützen. Parse 5.1 erreicht in den vier von uns bewerteten Dimensionen einen Wert von 88,1 – eine Verbesserung von mehr als sieben Punkten gegenüber Parse 5.0 und die zweithöchste Punktzahl der 33 getesteten Systeme. Es belegt in jeder Dimension einen Platz unter den Top 5, wobei der größte Fortschritt bei der Textrichtigkeit zu verzeichnen ist (+10,2 Punkte).
Modell
Gesamt
Text
Formatierung
Tabellen
Formulare
Claude Opus 5.5
92,0
96,4
92,0
95,4
84,3
Cohere Parse 5.1
88,1
93,6
88,4
87,4
83,2
Mistral OCR 4.1
84,5
90,1
80,6
85,0
82,2
Google Cloud Document AI
82,4
79,1
79,9
88,1
82,3
Cohere Parse 5.0
80,9
83,4
83,6
81,2
75,3
Azure Document Intelligence
79,2
79,7
76,8
76,8
83,5
Granite Docling V2 2B
77,7
83,7
79,1
68,8
79,3
Amazon Textract
73,1
67,8
70,4
76,8
77,4
Tabelle 1: ParseBench 2-Ergebnisse nach Dimensionen.
Die Punktzahlen basieren auf einer Skala von 100 und stammen von den offiziellen
ParseBench 2
-Bewertern; der Gesamtwert ist der Durchschnitt der vier dargestellten Dimensionen. Layout- und Diagrammdimensionen werden nicht bewertet.
Erweiterte mehrsprachige Abdeckung und höhere Genauigkeit
Schriftsystemfamilie
Von Parse 5.1 unterstützte Sprachen
Latein
Englisch, Französisch, Deutsch, Italienisch, Portugiesisch, Spanisch,
Afrikaans
,
Albanisch
,
Aserbaidschanisch
,
Katalanisch
,
Kroatisch
,
Tschechisch
,
Dänisch
,
Niederländisch
,
Estnisch
,
Filipino (Tagalog)
,
Finnisch
,
Ungarisch
,
Indonesisch
,
Irisch
,
Javanisch
,
Lettisch
,
Litauisch
,
Malaiisch
,
Maltesisch
,
Norwegisch (Bokmål)
,
Polnisch
,
Rumänisch
,
Slowakisch
,
Slowenisch
,
Somali
,
Suaheli
,
Schwedisch
,
Türkisch
,
Usbekisch
,
Vietnamesisch
,
Yoruba
,
Zulu
CJK
Chinesisch (vereinfacht)
,
Chinesisch (traditionell)
, Japanisch, Koreanisch
Kyrillisch
Belarussisch
,
Bulgarisch
,
Kasachisch
,
Kirgisisch
,
Mazedonisch
,
Mongolisch
,
Russisch
,
Serbisch
,
Tadschikisch
,
Ukrainisch
Indisch
Bengali
,
Gujarati
,
Hindi
,
Kannada
,
Malayalam
,
Marathi
,
Nepali
,
Odia
,
Punjabi
,
Tamil
,
Telugu
Arabisch und Hebräisch (RTL)
Arabisch,
Zentralkurdisch (Sorani)
,
Hebräisch
,
Persisch
,
Urdu
Andere Schriftsysteme
Amharisch
,
Armenisch
,
Birmanisch
,
Georgisch
,
Griechisch
,
Khmer
,
Lao
,
Sinhala
,
Thai
Tabelle 2. Von Parse 5.1 unterstützte Sprachen, gruppiert nach Schriftsystemfamilie.
Neu in Parse 5.1 enthaltene Sprachen sind unterstrichen. Das Training umfasste zudem Daten für weitere Sprachen mit begrenzten Ressourcen.
Im MDPBench, einem Benchmark, der die Parsing-Leistung in 17 Sprachen anhand digitaler Dokumente und fotografierter Seiten bewertet, erreicht Parse 5.1 das gleiche Ergebnis wie Claude Opus 5.5 und übertrifft alle Hyperscaler-Dienste mit einer Gesamtpunktzahl von 89,6 im Vergleich zu 71,0 für Parse 5.0.
Abbildung 3. Gesamtwertung im MDPBench.
Die offizielle
MDPBench
-Bewertung (maximal 100 Punkte) kombiniert die Genauigkeit bei Text-, Formel- und Tabellenverarbeitung. MDPBench umfasst 17 Sprachen, wobei für jede Sprache sowohl digitale Dokumente als auch Fotos davon – aufgenommen in Innen- und Außenräumen sowie in gefaltem, verschwommenem oder Schatten betroffenen Zustand – verwendet werden. Die Ranglisten für Textaufgaben berücksichtigen alle 33 getesteten Systeme.
Die deutlichsten Verbesserungen zeigen sich, wie zu erwarten war, bei Sprachen, die zuvor nur im Zero-Shot-Verfahren verarbeitet wurden – darunter vereinfachtes Chinesisch (von 47,2 auf 88,7) und Russisch (von 61,1 auf 87,7). Parse 5.1 erzielt in Thai mit 90,2 Punkten die höchste Bewertung aller 33 getesteten Systeme (zuvor 28,2) und übertrifft zudem Claude Opus 5.5 im traditionellen Chinesisch.
Modell
Vietnamesisch
Thai
Chinesisch (vereinfacht)
Chinesisch (traditionell)
Russisch
Hindi
Cohere Parse 5.1
87,7
90,2
88,7
88,3
87,7
89,1
Claude Opus 5.5
88,1
87,0
90,0
83,5
93,4
94,4
Azure Document Intelligence
91,0
87,7
86,0
84,1
88,8
91,5
Google Cloud Document AI
81,1
86,9
87,5
71,1
84,8
92,6
Mistral OCR 4.1
84,7
87,6
89,2
76,1
77,8
74,7
Granite Docling V2 2B
77,2
71,3
81,9
74,4
80,3
67,5
Cohere Parse 5.0
62,7
28,2
47,2
70,6
61,1
64,6
Amazon Textract
56,6
59,0
47,1
51,8
42,1
59,5
Tabelle 3: MDPBench-Ergebnisse nach neu unterstützter Sprache.
Bewertung auf einer Skala von 100.
Um die Leistung über eine breitere Palette von Sprachen zu bewerten, nutzen wir MultilingualPDFs – unseren internen Evaluierungssatz, der 47 Sprachen abdeckt. Hier belegt Parse 5.1 sowohl bei der Text- als auch bei der Tabellen-Genauigkeit den ersten Platz und übertrifft damit alle spezialisierten Parser sowie Vision-Language-Modelle der Konkurrenz.
Abbildung 5: Genauigkeit von Text und Tabellen in mehrsprachigen PDFs.
Links: Text-F1-Wert, gemittelt über 47 Sprachen. Rechts: F1-Wert für Tabellenzahlen auf 300 Tabellenseiten in denselben Sprachen. Beide Werte sind auf einer Skala von 100 basierend. MultilingualPDFs ist Coheres interner Evaluierungssatz; der Textwert basiert auf 50 Seiten pro Sprache.
Zuverlässiges Parsing auch unter anspruchsvollen Bedingungen bei der Dokumenterfassung.
Parse 5.1 ist deutlich zuverlässiger beim Verarbeiten von Dokumenten, die außerhalb kontrollierter Bedingungen erfasst wurden. Bei fotografierten Seiten erreicht es auf MDPBench einen Wert von 88,4 – eine Steigerung gegenüber Parse 5.0 (62,7) und ein besseres Ergebnis als alle anderen getesteten Systeme.
Abbildung 6: Genauigkeit bei qualitativ minderwertigen und fotografierten Dokumenten.
Gesamtpunktzahl (von 100) gemäß dem offiziellen Evaluator jedes Benchmarks.
PureDocBench
bewertet saubere, digital beeinträchtigte sowie mit dem Smartphone fotografierte Versionen derselben Seiten;
Real5-OmniDocBench
bewertet gescannte, verzerrte, vom Bildschirm fotografierte, schlecht beleuchtete und schräge Aufnahmen; die
MDPBench
-Spalte bezieht sich ausschließlich auf fotografierte Seiten.
Höhere Durchsatzraten und optimiertes Preis-Leistungs-Verhältnis.
Auf einer einzelnen NVIDIA H100 GPU verarbeitet Parse 5.1 8,7 Seiten pro Sekunde – fast viermal so viele wie Parse 5.0 (2,3) in derselben Konfiguration. Es ist zudem schneller als alle getesteten Open-Weight-Modelle, die in puncto Genauigkeit maximal 9 Punkte weniger erreichen.
Abbildung 7: Durchsatz im Vergleich zur Genauigkeit bei selbst gehosteten Modellen.
Seiten pro Sekunde auf einer einzelnen NVIDIA H100 GPU, gemessen an demselben Satz von etwa 6.900 Benchmark-Seiten für jedes Modell. Jedes Modell nutzt die in seiner Model Card empfohlene Serving-Konfiguration, einschließlich spekulativer Dekodierung, sofern verfügbar; Parse 5.1 arbeitet mit bis zu 256 gleichzeitig verarbeiteten Seiten. Der Durchschnittswert entspricht dem Mittelwert aus 12 Benchmarks aus Abbildung 1.
Mit Kosten von 1,00 $ pro 1.000 Seiten bietet Parse 5.1 ein herausragendes Preis-Leistungs-Verhältnis. Es erreicht 95 % des durchschnittlichen Benchmark-Ergebnisses von Claude Opus 5.5 bei nur etwa 1,4 % der geschätzten Kosten. Zudem übertrifft es führende spezialisierte Parser: Es liefert eine höhere Genauigkeit als Google Cloud Document AI und Azure Document Intelligence bei einem Zehntel des Listenpreises und übertrifft den Benchmark-Wert von Mistral OCR 4.1 um 5,3 Punkte bei einem Viertel der Kosten.
Abbildung 8: Preis gegenüber Genauigkeit.
Listet den Preis pro 1.000 Seiten im Vergleich zum Durchschnittswert der 12 Benchmarks aus Abbildung 1. Preise für Frontier-Modelle sind Schätzungen, die auf Token-Preisen und nicht auf Preisen pro Seite basieren. Google Cloud Document AI und Azure Document Intelligence nutzen ihre Layout-Tarifstufen, während Amazon Textract seine Tabellen-Tarifstufe verwendet, die auch das Layout umfasst.
Verfügbarkeit, Bereitstellung und Migration
Parse 5.1 ist ab sofort über die
Cohere API und Model Vault
, auf
Microsoft Foundry
und
Amazon SageMaker
, sowie für die private Bereitstellung auf Ihrer eigenen Infrastruktur verfügbar. Die Preise für die Cohere API betragen 1,00 $ pro 1.000 Seiten. Sie können Parse 5.1 auch kostenlos mit einem Test-API-Key ausprobieren.
Das Upgrade erfordert keine Änderungen an den API-Inputs oder -Outputs. Nutzer der Cohere API können wechseln, indem sie den Modellnamen auf
parse-v5.1
setzen. Anfragen an
parse-v5.0
funktionieren weiterhin mit einem Hinweis auf die bevorstehende Einstellung, bis Parse 5.0 am 15. Februar 2027 abgekündigt wird. Alle neuen Model-Vault- und Marketplace-Bereitstellungen nutzen Parse 5.1.
Für Teams, die Parse privat betreiben, empfehlen wir den Wechsel zum Parse 5.1-Container, da Parse 5.0-Container nicht mehr gewartet werden.
Kontaktieren Sie unser Team
oder konsultieren Sie die
Dokumentation
für Details zur Migration.
Wichtige Mitwirkende
Violet Dang, Clifton Poth, Jeremy Pekmez, Florian Schneider, Arthur Maciejewicz, Halyna Muliava, Dennis Zhao, Timothy Ang, Carlos Lassance, Nils Reimers.
Blog
Written By
Cohere Team
Tags
Product Launch
Technology
Share
AI isn’t a shortcut.
It’s how business gets ahead.
Contact sales
