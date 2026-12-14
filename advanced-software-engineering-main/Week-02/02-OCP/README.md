# Ushtrimi 02 • Open–Closed Principle (OCP)

**Si mund të shtojmë një plan tarifor pa ndryshuar logjikën e rezervimit ose metodën që zgjedh formulën?**

Në ushtrimin SRP shqyrtuam përgjegjësitë e shërbimit të rezervimit. Këtu llogaritja e çmimit tashmë ndodhet në PricingService. Çdo plan i ri ende kërkon ndërhyrje në të njëjtën metodë. Detyra juaj është të ndryshoni këtë pjesë të dizajnit.

## Kërkesa nga zyra e financave

Kursi Java Advanced kushton 100 €. Universiteti kërkon të shtojë planin STAFF me 25% zbritje. Shumat ruhen në centë. Përdorni tarifa jonegative dhe hiqni pjesën thyesore pas llogaritjes së çmimit përfundimtar.

| Plani | Zbritja | Çmimi për 10 000 centë |
|---|---:|---:|
| STANDARD | 0% | 10 000 |
| STUDENT | 10% | 9 000 |
| PROFESSOR | 20% | 8 000 |
| ALUMNI | 15% | 8 500 |
| Emër i panjohur | 0% | 10 000 |
| STAFF (kërkesë e re) | 25% | 7 500 |

## Ekzekutimi

Zgjidhni një gjuhë. Filloni nga rrënja e repository-t dhe ekzekutoni vetëm bllokun përkatës. Demonstrimi tregon rezervimin e Anës dhe refuzimin e Benit kur nuk ka vend. Testet kontrollojnë edhe tarifat e tjera.

### Java me JDK 21

```bash
cd Week-02/02-OCP/Java
javac -encoding UTF-8 -d out src/*.java
java -cp out Main
java -cp out PricingTest
java -cp out ReservationTest
```

### C# me .NET 8 SDK

```bash
cd Week-02/02-OCP/CSharp
dotnet run
dotnet run -- --test
```

### Python 3.10 ose më i ri

```bash
cd Week-02/02-OCP/Python
python main.py
python -m unittest -v
```

Përdorni python3 nëse kështu quhet komanda në sistemin tuaj.

## Detyra për 60 minuta

1. **10 minuta.** Ekzekutoni testet fillestare. Gjeni ku PricingService vendos çfarë ndodh me një emër të panjohur. Parashikoni rezultatin për STAFF.
2. **10 minuta.** Shtoni një provë për STAFF me hyrje 10 000 dhe pritje 7 500. Ekzekutojeni përpara refaktorimit. Shpjegoni pse aktualisht merrni 10 000.
3. **25 minuta.** Ndani formulat nga mekanizmi që zgjedh tarifën. Përdorni një kontratë të përbashkët ose funksione të këmbyeshme. Regjistroni planet ekzistuese dhe më pas shtoni STAFF. Mos shtoni degëzim të ri sipas emrit të planit te metoda që zgjedh formulën.
4. **10 minuta.** Verifikoni se STAFF për 12 345 centë jep 9 258 centë. Për një kurs të ri me një vend të lirë, provoni rezervimin e një punonjësi dhe kontrolloni çmimin e ruajtur, pagesën dhe mesazhin. Përsëritni provat e Anës dhe Benit.
5. **5 minuta.** Përshkruani në Pull Request ku do të shtonit nesër një plan tjetër. Cilat metoda mbeten të pandryshuara? Pse vetëm zhvendosja e kushteve në një klasë tjetër nuk e zgjidh problemin?

## Kushtet e dorëzimit

- Ruani të gjitha testet ekzistuese dhe shtoni provat e reja.
- Mbajeni llogaritjen e çmimit jashtë metodës së rezervimit.
- Pas refaktorimit, demonstroni se një formulë e re kërkon vetëm implementim ose konfigurim të ri dhe testet përkatëse.
- Dorëzoni në degën refactor/ocp vetëm variantin e gjuhës që zgjodhët. Shihni [udhëzimet e Git](../../README.md).
