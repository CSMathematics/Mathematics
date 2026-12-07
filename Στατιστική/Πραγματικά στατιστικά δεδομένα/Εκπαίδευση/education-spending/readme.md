# Government spending on education per student - Data package

This data package contains the data that powers the chart ["Government spending on education per student"](https://ourworldindata.org/grapher/education-spending?v=1&csvType=full&useColumnShortNames=false&spending_type=per_student&level=all) on the Our World in Data website. It was downloaded on October 24, 2026.

### Active Filters

A filtered subset of the full data was downloaded. The following filters were applied:

## CSV structure

Each row is an observation for an entity (usually a country or region) at a timepoint.

- "Entity" — the name of the entity, e.g. "United States".
- "Code" — our internal entity code. For most countries this is the [ISO alpha-3](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) code, e.g. "USA"; historical and other non-standard entities get a custom code.
- "Year" or "Day" — the timepoint. Annual data has a "Year" column holding an integer year; otherwise a "Day" column holds a date string in the form "YYYY-MM-DD".
- The final column is the data column — the time series that powers the chart. Downloaded with the "full data" option it corresponds to the time series below; with "only selected data visible in the chart" it is transformed depending on the chart type, so the correspondence may be less direct.


## Metadata.json structure

The .metadata.json file contains metadata about the data package. The "charts" key contains information to recreate the chart, like the title, subtitle etc. The "columns" key contains information about each of the columns in the csv, like the unit, timespan covered, citation for the data etc.

## How we process data at Our World in Data

Our World in Data is almost never the original producer of the data - almost all of the data we use has been compiled by others. If you want to re-use data, it is your responsibility to ensure that you adhere to the sources' license and to credit them correctly. Please note that a single time series may have more than one source - e.g. when we stitch together data from different time periods by different producers or when we calculate per capita metrics using population data from a second source.

Preparing this data involves several processing steps. Depending on the data, this can include standardizing country names and world region definitions, converting units, calculating derived indicators such as per capita measures, as well as adding or adapting metadata such as the name or the description given to an indicator.
[Read about our data pipeline](https://docs.owid.io/projects/etl/).

## Detailed information about the data


### Government spending on education per student (international-$)
Total annual general government spending on education across all levels, per student, expressed in constant international-$.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1990–2025  
Unit: international-$  
Source: UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data

#### What you should know about this data
- This indicator shows how much a government spends per student per year at a particular level of education, expressed in constant international-$.
- It is calculated by dividing total annual government spending by the number of students currently enrolled, and then adjusted for inflation and differences in purchasing power between countries. This makes it possible to compare annual investment levels across education systems and over time.
- It includes all forms of public education spending — from teacher salaries and textbooks to school maintenance, capital projects like building classrooms, and external funding from international donors that flows through government budgets.
- Figures are initially reported in local currency, then converted using purchasing power parity (PPP) exchange rates and adjusted to a constant base year. This ensures the numbers reflect real resource commitments rather than changes in local prices or currency fluctuations.
- Higher values suggest that more resources are available per student in a given year — which could support better infrastructure, teaching quality, and learning environments. But it doesn’t tell us how effectively the money is used, or whether outcomes are improving.
- This is one of the most useful measures for understanding how governments fund education relative to the size of their student population. It’s especially helpful when comparing countries with different overall budgets or economic conditions.
- This indicator represents *annual spending per student*, not the total cost of completing an entire cycle of education (e.g. all years of primary or secondary).

#### Notes on our processing step for this indicator
This indicator was calculated by dividing the total government expenditure on education at a specific level by the number of students enrolled at that level.


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### UNESCO Institute for Statistics – UNESCO Institute for Statistics (UIS) – Education

The UNESCO Institute for Statistics (UIS) is the official and trusted source of internationally-comparable data on education, science, culture and communication. As the official statistical agency of UNESCO, the UIS produces a wide range of state-of-the-art databases to fuel the policies and investments needed to transform lives and propel the world towards its development goals. The UIS provides free access to data for all UNESCO countries and regional groupings from 1970 to the most recent year available.

Producer: UNESCO Institute for Statistics  
Published: 2026-02-01  
Retrieved on: 2026-05-12  
Retrieved from: https://databrowser.uis.unesco.org/resources/bulk  
Direct download: https://download.uis.unesco.org/bdds/202602/OPRI.zip  
License: CC BY 3.0 IGO (https://databrowser.uis.unesco.org/terms-and-conditions)  

Citation: UNESCO Institute for Statistics (UIS), Education, https://uis.unesco.org/bdds, 2026.

    