Health Study Assignment

Inlämningsuppgift i kursen Pythonprogrammering och statistisk dataanalys.

1. Projektbeskrivning

I detta projekt analyseras ett hälsorelaterat dataset med hjälp av Python och statistiska metoder.

Syftet är att undersöka samband och skillnader i hälsodata samt att tillämpa statistiska metoder för att analysera och tolka resultaten.

Projektet är uppdelat i två delar. Del 1 fokuserar på statistisk dataanalys, visualisering och simulering. Del 2 bygger vidare på analysen genom modularisering, objektorienterad programmering samt enkel och multipel linjär regression.

2. Innehåll och analys

Projektet innehåller bland annat:

Deskriptiv statistik: medelvärde, median, minimum och maximum.

Datavisualisering med histogram, boxplot och spridningsdiagram.

Analys av andelen individer med sjukdom.

Simulering med NumPy.

Konfidensintervall med normalapproximation och bootstrap.

Hypotesprövning med Welch's t-test.

Simulering av statistisk styrka (power).

Modularisering av statistiska beräkningar.

Objektorienterad programmering med klassen `HealthAnalyzer`.

Enkel och multipel linjär regression.

Uppdelning av tränings- och testdata.

Utvärdering och jämförelse av regressionsmodeller med R².

Reproducerbara simuleringar med slumpfrön (seed).

3. Dataset

Analysen använder health_study_dataset.csv.

Datasetet innehåller information om bland annat ålder, kön, längd, vikt, blodtryck, kolesterol, rökning och sjukdom.

4. Verktyg och bibliotek

Projektet använder:

Python

NumPy

Pandas

Matplotlib

SciPy

Scikit-learn

Jupyter Notebook

5. Projektstruktur

`health_study_analysis.ipynb`: Projektets huvudsakliga analys.

`health_study_dataset.csv`: Datasetet som används i analysen.

`health_analysis/statistics.py`: Återanvändbara statistiska funktioner.

`health_analysis/analyzer.py`: Klassen HealthAnalyzer med metoder för statistik och visualisering.

`requirements.txt`: Projektets paketberoenden.

`health_analysis/__init__.py`: Markerar mappen som ett Python-paket.

`.gitignore`: Anger vilka filer och mappar som inte ska versionshanteras.

6. Installation

Projektet har utvecklats och testats i Windows med Git Bash.

För att köra projektet behöver Python vara installerat.

Öppna en terminal i projektets rotmapp och följ stegen nedan.

### 1. Skapa en virtuell miljö

```bash
python -m venv .venv
```

### 2. Aktivera den virtuella miljön

Windows (Git Bash):

```bash
source .venv/Scripts/activate
```

### 3. Installera projektets beroenden

```bash
python -m pip install -r requirements.txt
```

Samtliga paketberoenden och deras versionsnummer
finns angivna i `requirements.txt`.

7. Köra projektet

1. Öppna `health_study_analysis.ipynb` i Jupyter Notebook
   eller Visual Studio Code.
2. Välj den virtuella miljön (`.venv`) som Python-kernel.
3. Kör samtliga celler från början till slut.

Datasetet `health_study_dataset.csv` och mappen
`health_analysis` behöver finnas kvar i projektets rotmapp
för att analysen ska fungera.

8. Python-version

Projektet har utvecklats och testats med Python 3.14.8.