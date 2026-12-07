# Productivity: output per hour worked - Data package

This data package contains the data that powers the chart ["Productivity: output per hour worked"](https://ourworldindata.org/grapher/labor-productivity-per-hour-pennworldtable?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website. It was downloaded on October 26, 2026.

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


### Productivity: output per hour worked
Productivity is calculated as GDP divided by the total number of hours worked in the economy. This data is adjusted for inflation and differences in living costs between countries.
Last updated: October 9, 2025  
Next expected update: April 2027  
Date range: 1950–2023  
Unit: international-$ in 2021 prices per hour  
Source: Feenstra et al. – Penn World Table (2025) – with major processing by Our World in Data  

#### How to cite this data

Feenstra et al. – Penn World Table (2025) – with major processing by Our World in Data

#### What you should know about this data
- This data is adjusted for inflation and differences in living costs between countries.
- This data is expressed in international-$ at 2021 prices, using a multiple benchmark approach that incorporates PPP estimates from all available benchmark years.

#### Notes on our processing step for this indicator
We calculated productivity by dividing GDP (output side, multiple price benchmarks) by the number of people in work (employees and self-employed) and the average hours they work.

We excluded values considered outliers in the original dataset (`i_outlier = "Outlier"`), due to implausible relative prices (PPPs divided by exchange rates).

We replaced GDP values for Bermuda with different estimates (output side, single price benchmark) due to the unusual changes on prices in this country.


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### Feenstra et al. – Penn World Table

PWT version 11.0 is a database with information on relative levels of income, output, input and productivity, covering 185 countries between 1950 and 2023.

Producer: Feenstra et al.  
Published: 2025-10-07  
Retrieved on: 2025-10-09  
Retrieved from: https://www.rug.nl/ggdc/productivity/pwt/  
Direct download: https://dataverse.nl/api/access/datafile/554105  
License: CC BY 4.0 (https://www.rug.nl/ggdc/productivity/pwt/)  

Citation: Feenstra, Robert C., Robert Inklaar and Marcel P. Timmer (2015), "The Next Generation of the Penn World Table" American Economic Review, 105(10), 3150-3182, available for download at www.ggdc.net/pwt

    