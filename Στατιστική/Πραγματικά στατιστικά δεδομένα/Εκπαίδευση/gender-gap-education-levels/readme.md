# Gender gap in primary, secondary and tertiary education - Data package

This data package contains the data that powers the chart ["Gender gap in primary, secondary and tertiary education"](https://ourworldindata.org/grapher/gender-gap-education-levels?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website.

### Active Filters

A filtered subset of the full data was downloaded. The following filters were applied:

## CSV structure

Each row is an observation for an entity (usually a country or region) at a timepoint.

- "Entity" — the name of the entity, e.g. "United States".
- "Code" — our internal entity code. For most countries this is the [ISO alpha-3](https://en.wikipedia.org/wiki/ISO_3166-1_alpha-3) code, e.g. "USA"; historical and other non-standard entities get a custom code.
- "Year" or "Day" — the timepoint. Annual data has a "Year" column holding an integer year; otherwise a "Day" column holds a date string in the form "YYYY-MM-DD".
- Every remaining column is a data column, each one a time series. Downloaded with the "full data" option each corresponds to one time series below; with "only selected data visible in the chart" they are transformed depending on the chart type, so the correspondence may be less direct.


## Metadata.json structure

The .metadata.json file contains metadata about the data package. The "charts" key contains information to recreate the chart, like the title, subtitle etc. The "columns" key contains information about each of the columns in the csv, like the unit, timespan covered, citation for the data etc.

## How we process data at Our World in Data

Our World in Data is almost never the original producer of the data - almost all of the data we use has been compiled by others. If you want to re-use data, it is your responsibility to ensure that you adhere to the sources' license and to credit them correctly. Please note that a single time series may have more than one source - e.g. when we stitch together data from different time periods by different producers or when we calculate per capita metrics using population data from a second source.

Preparing this data involves several processing steps. Depending on the data, this can include standardizing country names and world region definitions, converting units, calculating derived indicators such as per capita measures, as well as adding or adapting metadata such as the name or the description given to an indicator.
[Read about our data pipeline](https://docs.owid.io/projects/etl/).

## Detailed information about each time series


### Net enrollment rate in primary education among girls
Share of girls of primary school age (typically 6–11 years) who are enrolled in primary education.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1820–2025  
Unit: %  
Source: UNESCO Institute for Statistics (2026); Lee and Lee (2016) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026); Lee and Lee (2016) – with minor processing by Our World in Data

#### What you should know about this data
- This indicator combines data from two sources. Where UNESCO administrative records are available (from as early as the 1970s for some countries), those are used. Before 1985, where UNESCO data is not available, it draws on adjusted enrollment ratios from [Lee and Lee (2016)](https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html) — modified gross enrollment ratios that account for grade repetition, serving as the best available approximation of net enrollment rates for periods when age-specific enrollment data were not widely collected.
- The net enrollment rate shows what share of children are enrolled at the education level intended for their age — for example, a rate of 90% means 90% of children in the official age group are enrolled at that level.
- A rate below 100% doesn't necessarily mean those children are out of school — some may be enrolled at a different level than expected for their age.

#### Notes on our processing step for this indicator
- UNESCO OPRI data (based on school censuses that track enrollment by individual age) is used wherever available. Before 1985, for country-years without UNESCO coverage, data comes from [Lee and Lee (2016)](https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html), whose enrollment ratios adjust for grade repetition, bringing them closer to a true net enrollment rate than raw gross enrollment ratios.


### Net enrollment rate in primary education among boys
Share of boys of primary school age (typically 6–11 years) who are enrolled in primary education.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1820–2025  
Unit: %  
Source: UNESCO Institute for Statistics (2026); Lee and Lee (2016) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026); Lee and Lee (2016) – with minor processing by Our World in Data

#### What you should know about this data
- This indicator combines data from two sources. Where UNESCO administrative records are available (from as early as the 1970s for some countries), those are used. Before 1985, where UNESCO data is not available, it draws on adjusted enrollment ratios from [Lee and Lee (2016)](https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html) — modified gross enrollment ratios that account for grade repetition, serving as the best available approximation of net enrollment rates for periods when age-specific enrollment data were not widely collected.
- The net enrollment rate shows what share of children are enrolled at the education level intended for their age — for example, a rate of 90% means 90% of children in the official age group are enrolled at that level.
- A rate below 100% doesn't necessarily mean those children are out of school — some may be enrolled at a different level than expected for their age.

#### Notes on our processing step for this indicator
- UNESCO OPRI data (based on school censuses that track enrollment by individual age) is used wherever available. Before 1985, for country-years without UNESCO coverage, data comes from [Lee and Lee (2016)](https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html), whose enrollment ratios adjust for grade repetition, bringing them closer to a true net enrollment rate than raw gross enrollment ratios.


### Net enrollment rate in lower secondary education among girls
Share of girls of lower secondary school age (typically 12–14 years) who are enrolled in lower secondary education.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1970–2025  
Unit: %  
Source: UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data

#### What you should know about this data
- The net enrollment rate shows what percentage of children are enrolled at the education level intended for their age.
- It compares children enrolled at the correct level for their age to the total population in that same age group. For example, a primary school net enrollment of 90% means 90% of children between the ages of 6 and 11 years are enrolled in primary school. Children who are not enrolled in school or are enrolled at another education level are not counted here.
- The highest possible value is 100%, which would mean all children of the right age are enrolled where they should be. High rates indicate that most children are progressing through school at the expected pace.
- A rate of 90% doesn't necessarily mean 10% of children are out of school entirely — some may be enrolled at different levels (either higher or lower) than expected for their age, but these students aren't counted in the net rate.
- The data comes from school administrative records that track enrollment by individual age, combined with population estimates from national statistics offices or UN sources.


### Net enrollment rate in lower secondary education among boys
Share of boys of lower secondary school age (typically 12–14 years) who are enrolled in lower secondary education.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1970–2025  
Unit: %  
Source: UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data

#### What you should know about this data
- The net enrollment rate shows what percentage of children are enrolled at the education level intended for their age.
- It compares children enrolled at the correct level for their age to the total population in that same age group. For example, a primary school net enrollment of 90% means 90% of children between the ages of 6 and 11 years are enrolled in primary school. Children who are not enrolled in school or are enrolled at another education level are not counted here.
- The highest possible value is 100%, which would mean all children of the right age are enrolled where they should be. High rates indicate that most children are progressing through school at the expected pace.
- A rate of 90% doesn't necessarily mean 10% of children are out of school entirely — some may be enrolled at different levels (either higher or lower) than expected for their age, but these students aren't counted in the net rate.
- The data comes from school administrative records that track enrollment by individual age, combined with population estimates from national statistics offices or UN sources.


### Net enrollment rate in upper secondary education among girls
Share of girls of upper secondary school age (typically 15–17 years) who are enrolled in upper secondary education.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1970–2025  
Unit: %  
Source: UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data

#### What you should know about this data
- The net enrollment rate shows what percentage of children are enrolled at the education level intended for their age.
- It compares children enrolled at the correct level for their age to the total population in that same age group. For example, a primary school net enrollment of 90% means 90% of children between the ages of 6 and 11 years are enrolled in primary school. Children who are not enrolled in school or are enrolled at another education level are not counted here.
- The highest possible value is 100%, which would mean all children of the right age are enrolled where they should be. High rates indicate that most children are progressing through school at the expected pace.
- A rate of 90% doesn't necessarily mean 10% of children are out of school entirely — some may be enrolled at different levels (either higher or lower) than expected for their age, but these students aren't counted in the net rate.
- The data comes from school administrative records that track enrollment by individual age, combined with population estimates from national statistics offices or UN sources.


### Net enrollment rate in upper secondary education among boys
Share of boys of upper secondary school age (typically 15–17 years) who are enrolled in upper secondary education.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1970–2025  
Unit: %  
Source: UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data

#### What you should know about this data
- The net enrollment rate shows what percentage of children are enrolled at the education level intended for their age.
- It compares children enrolled at the correct level for their age to the total population in that same age group. For example, a primary school net enrollment of 90% means 90% of children between the ages of 6 and 11 years are enrolled in primary school. Children who are not enrolled in school or are enrolled at another education level are not counted here.
- The highest possible value is 100%, which would mean all children of the right age are enrolled where they should be. High rates indicate that most children are progressing through school at the expected pace.
- A rate of 90% doesn't necessarily mean 10% of children are out of school entirely — some may be enrolled at different levels (either higher or lower) than expected for their age, but these students aren't counted in the net rate.
- The data comes from school administrative records that track enrollment by individual age, combined with population estimates from national statistics offices or UN sources.


### Gross enrollment ratio in tertiary education among women
Share of female students enrolled in tertiary education, regardless of age, relative to the female population of official tertiary school age.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1820–2025  
Unit: %  
Source: UNESCO Institute for Statistics (2026); Lee and Lee (2016) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026); Lee and Lee (2016) – with minor processing by Our World in Data

#### What you should know about this data
- This indicator combines data from two sources. Where UNESCO administrative records are available, those are used. Before 1985, where UNESCO data is not available, it draws on gross enrollment ratios from [Lee and Lee (2016)](https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html).
- The gross enrollment ratio counts all students enrolled at a given education level, regardless of age — including those who started late or repeated grades. Values can exceed 100% for this reason.
- A value well below 100% suggests many children of the official age are not enrolled at that level. A value well above 100% often signals high rates of grade repetition or late entry.

#### Notes on our processing step for this indicator
- UNESCO SDG data (based on administrative records that track enrollment by age and education level) is used wherever available. Before 1985, for country-years without UNESCO coverage, data comes from [Lee and Lee (2016)](https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html), which reported gross enrollment ratios for tertiary education.


### Gross enrollment ratio in tertiary education among men
Share of male students enrolled in tertiary education, regardless of age, relative to the male population of official tertiary school age.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1820–2025  
Unit: %  
Source: UNESCO Institute for Statistics (2026); Lee and Lee (2016) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026); Lee and Lee (2016) – with minor processing by Our World in Data

#### What you should know about this data
- This indicator combines data from two sources. Where UNESCO administrative records are available, those are used. Before 1985, where UNESCO data is not available, it draws on gross enrollment ratios from [Lee and Lee (2016)](https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html).
- The gross enrollment ratio counts all students enrolled at a given education level, regardless of age — including those who started late or repeated grades. Values can exceed 100% for this reason.
- A value well below 100% suggests many children of the official age are not enrolled at that level. A value well above 100% often signals high rates of grade repetition or late entry.

#### Notes on our processing step for this indicator
- UNESCO SDG data (based on administrative records that track enrollment by age and education level) is used wherever available. Before 1985, for country-years without UNESCO coverage, data comes from [Lee and Lee (2016)](https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html), which reported gross enrollment ratios for tertiary education.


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

### Lee and Lee – Human Capital in the Long Run

Datasets on estimated school enrollment ratios from 1820 to 2010 and estimated educational attainment for the total, female, and male populations from 1870 to 2010. The estimates are available in five-year intervals for 111 countries.

Datasets were last updated in 2021 September. The research provides insightful analysis on the progression and trends of educational attainment over a long historical period, offering a comprehensive understanding of educational developments globally.

Producer: Lee and Lee  
Published: 2016  
Retrieved on: 2023-11-20  
Retrieved from: https://barrolee.github.io/BarroLeeDataSet/DataLeeLee.html  
License: 2021 by Robert J. Barro and Jong-Wha Lee. (https://barrolee.github.io/BarroLeeDataSet/OUPProj.html)  

Citation: Lee, Jong-Wha and Hanol Lee, 2016, “Human Capital in the Long Run,” Journal of Development Economics, vol. 122, pp. 147-169.

    