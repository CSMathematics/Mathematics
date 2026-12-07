# Fish and seafood production - Data package

This data package contains the data that powers the chart ["Fish and seafood production"](https://ourworldindata.org/grapher/fish-seafood-production?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website. It was downloaded on October 24, 2026.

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


### Fish and seafood - Production (tonnes)
Last updated: February 25, 2026  
Next expected update: February 2027  
Date range: 1961–2023  
Unit: tonnes  
Source: Food and Agriculture Organization of the United Nations (2025) – processed by Our World in Data  

#### How to cite this data

Food and Agriculture Organization of the United Nations (2025) – processed by Our World in Data

#### How this data is described by its producers
Item: Fish, Seafood


Metric: Production

Description: Figures relate to the total domestic production whether inside or outside the agricultural sector, i.e. it includes non-commercial production and production from kitchen gardens. Unless otherwise indicated, production is reported at the farm level for crop and livestock products (i.e. in the case of crops, excluding harvesting losses) and in terms of live weight for fish items (i.e. the actual ex-water weight at the time of the catch). All data shown relate to total meat production from both commercial and farm slaughter. Data are expressed in terms of dressed carcass weight, excluding offal and slaughter fats. Production of beef and buffalo meat includes veal; mutton and goat meat includes meat from lambs and kids; pig meat includes bacon and ham in fresh equivalent. Poultry meat includes meat from all domestic birds and refers, wherever possible, to ready-to-cook weight. Source: FAO Statistics Division

#### Notes on our processing step for this indicator
The latest FAOSTAT release (published on 2025-10-28) is missing data for Benin, Burundi, Central African Republic, Chad, Dominica, Japan, Mali, Somalia, South Sudan, Sudan, and Togo, due to an ongoing review. To avoid data gaps, we sourced data for those countries from a previous FAOSTAT release.


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### Food and Agriculture Organization of the United Nations – Food Balances: Food Balances (-2013, old methodology and population)

Food Balance Sheet presents a comprehensive picture of the pattern of a country's food supply during a specified reference period.

The food balance sheet shows for each food item - i.e. each primary commodity and a number of processed commodities potentially available for human consumption - the sources of supply and its utilization. The total quantity of foodstuffs produced in a country added to the total quantity imported and adjusted to any change in stocks that may have occurred since the beginning of the reference period gives the supply available during that period. On the utilization side a distinction is made between the quantities exported, fed to livestock, used for seed, put to manufacture for food use and non-food uses, losses during storage and transportation, and food supplies available for human consumption.

The per caput supply of each such food item available for human consumption is then obtained by dividing the respective quantity by the related data on the population actually partaking of it. Data on per caput food supplies are expressed in terms of quantity and - by applying appropriate food composition factors for all primary and processed products - also in terms of caloric value and protein and fat content.

Producer: Food and Agriculture Organization of the United Nations  
Published: 2023-03-10  
Retrieved on: 2026-02-25  
Retrieved from: http://www.fao.org/faostat/en/#data/FBSH  
Direct download: https://bulks-faostat.fao.org/production/FoodBalanceSheetsHistoric_E_All_Data_(Normalized).zip  
License: CC BY-NC-SA 3.0 IGO (http://www.fao.org/contact-us/terms/db-terms-of-use/en)  

Citation: Food and Agriculture Organization of the United Nations – Food Balances: Food Balances (-2013, old methodology and population) (2023).

### Food and Agriculture Organization of the United Nations – Food Balances: Food Balances (2010–)

A food balance sheet presents a comprehensive picture of the pattern of a country's food supply during a specified reference period.

The food balance sheet shows for each food item - i.e. each primary commodity and a number of processed commodities potentially available for human consumption - the sources of supply and its utilization. The total quantity of foodstuffs produced in a country added to the total quantity imported and adjusted to any change in stocks that may have occurred since the beginning of the reference period gives the supply available during that period. On the utilization side a distinction is made between the quantities exported, fed to livestock, used for seed, put to manufacture for food use and non-food uses, losses during storage and transportation, and food supplies available for human consumption.

The per caput supply of each such food item available for human consumption is then obtained by dividing the respective quantity by the related data on the population actually partaking of it. Data on per capita food supplies are expressed in terms of quantity and - by applying appropriate food composition factors for all primary and processed products - also in terms of caloric value and protein and fat content.

Producer: Food and Agriculture Organization of the United Nations  
Published: 2025-10-28  
Retrieved on: 2026-02-25  
Retrieved from: http://www.fao.org/faostat/en/#data/FBS  
Direct download: https://bulks-faostat.fao.org/production/FoodBalanceSheets_E_All_Data_(Normalized).zip  
License: CC BY-NC-SA 3.0 IGO (http://www.fao.org/contact-us/terms/db-terms-of-use/en)  

Citation: Food and Agriculture Organization of the United Nations – Food Balances: Food Balances (2010-) (2025).

    