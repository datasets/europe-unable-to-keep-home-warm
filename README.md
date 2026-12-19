The 2022 energy shock reversed a decade of progress in keeping European homes warm. The share of people in the EU who said they could not afford to keep their home adequately warm fell from 11% in 2012 to 6.9% in 2021, then rose to 10.6% in 2023; in 2025 it was 8.8%. Among people below the poverty line it was one in five. This dataset gives the share by country since 2003, for everyone and for people below and above the poverty line, from Eurostat's survey of income and living conditions.

## What stands out

- **Southern and eastern Europe fare worst**: in 2025 the share among EU countries was highest in Greece (18%), Lithuania (17%), Bulgaria (16%), Spain (16%) and Portugal (16%), and lowest in Finland (2.6%), Estonia and Poland (about 3%).
- **France doubled**: from 6% in 2021 to 12% in 2023 (its 2022 figure has a break in method), and still 11.5% in 2025, above the EU average.
- **Some countries have improved enormously**: in Bulgaria the share fell from 70% in 2006 to 16% in 2025, and in Poland from 34% to 3%.

## Data

- `data/unable-to-keep-home-warm.csv`: one row per country per year: the share of people unable to keep their home adequately warm, overall, below the poverty line and at or above it, with Eurostat's notes on breaks, estimates and provisional figures. It covers the EU, its 27 members, and Iceland, Norway, Switzerland, the United Kingdom (to 2018), Türkiye and Western Balkan countries where Eurostat has figures.

The figures come from EU-SILC, a household survey; the question asks whether the household can afford to keep its home adequately warm, so it measures what people report, not indoor temperatures. The poverty line is 60% of the national median income after adjusting for household size. Countries joined the survey in different years, and changes of method break some national series (marked in the notes); the EU figures before 2019 are Eurostat estimates.

## Source and licence

Eurostat, [Inability to keep home adequately warm (ilc_mdes01)](https://ec.europa.eu/eurostat/databrowser/view/ilc_mdes01/default/table), via the Eurostat dissemination API. Eurostat data may be reused free of charge with acknowledgement of the source, under CC BY 4.0 ([copyright notice](https://ec.europa.eu/eurostat/web/main/help/copyright-notice)); this package is also CC BY 4.0. Please credit Eurostat.

## Upkeep

Updated annually. A GitHub Actions job checks Eurostat monthly, rebuilds the file with `python3 scripts/build.py`, runs a data check (no empty, shrunken or reshaped files) and commits to the main branch if it passes. Eurostat adds each year's figures country by country through the following year and sometimes revises earlier ones.
