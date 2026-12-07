# Average effective age of retirement for women - Data package

This data package contains the data that powers the chart ["Average effective age of retirement for women"](https://ourworldindata.org/grapher/average-effective-retirement-women?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website. It was downloaded on October 26, 2026.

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


### Average effective age of retirement, women (OECD)
The average effective age at which women retired from the labor market.
Last updated: November 28, 2020  
Date range: 1970–2018  
Unit: years  
Source: OECD (2018) – processed by Our World in Data  

#### How to cite this data

OECD (2018) – processed by Our World in Data


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### OECD – Average effective age of retirement, by gender

The average effective age of retirement is calculated as a weighted average of (net) labor market withdrawals at different ages over a 5-year period for workers initially aged 40 and over.

The estimate for each year corresponds to the 5 year interval leading up to that year. For example, the observation for 1970 corresponds to (1965-70), 1971 to (1966-71) etc.

Labor force withdrawals are estimated based on changes in labor force participation rates rather than labor force levels to abstract from compositional effects. Estimates include both interpolations of census data as well as labor force surveys. For a breakdown by observation, see the [following spreadsheet](http://www.oecd.org/els/emp/Summary_1970%20values.xlsx).

Note: The estimates for women in Turkey are based on 3-yearly moving averages of participation rates for each 5-year age group.

The 'Europe average' series includes: Austria, Belgium, Bulgaria, Croatia, Cyprus, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden, United Kingdom.

Producer: OECD  
Published: 2018  
Retrieved on: 2020-11-28  
Retrieved from: http://www.oecd.org/els/emp/average-effective-age-of-retirement.htm  

Citation: OECD (2018). OECD Database on Average Effective Retirement Age.

    