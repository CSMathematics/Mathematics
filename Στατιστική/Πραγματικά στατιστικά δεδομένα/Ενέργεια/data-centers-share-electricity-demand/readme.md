# Share of total electricity demand used by data centers - Data package

This data package contains the data that powers the chart ["Share of total electricity demand used by data centers"](https://ourworldindata.org/grapher/data-centers-share-electricity-demand?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website. It was downloaded on October 24, 2026.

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


### Share of total electricity demand coming from data centers
Data center electricity consumption as a share of total electricity demand of the country or region. Data centers power a wide range of online services beyond AI, such as streaming services and cloud storage. The data does not allow a separate estimate for AI use.
Last updated: June 30, 2026  
Next expected update: June 2027  
Date range: 2020–2025  
Unit: %  
Source: International Energy Agency (2025); International Energy Agency (2026); Ember (2026) – with major processing by Our World in Data  

#### How to cite this data

International Energy Agency (2025); International Energy Agency (2026); Ember (2026) – with major processing by Our World in Data

#### What you should know about this data
- This indicator shows what share of a country’s or region’s total electricity demand comes from data centers.
- It covers total data-center electricity use (including cooling and other support systems), across both general-purpose and AI-specialized servers.
- The IEA does not publish a regional aggregate for Eurasia, which includes Russia.

#### Notes on our processing step for this indicator
We combine two sources: data center electricity consumption from the IEA (the numerator) and total electricity demand from [Ember](https://ember-energy.org/data/electricity-data-explorer/?tab=main&chart=trend&data=demand&fuel=total) (the denominator).

For each region, we build the denominator by summing Ember's electricity demand across the IEA member countries in that region. For the global estimate, we use Ember's world total directly rather than summing across the IEA's regional aggregates. The IEA does not publish a Eurasia aggregate in this dataset, and Eurasia includes Russia — one of the world's largest electricity consumers — so summing across the IEA regions would exclude Eurasia entirely and undercount global electricity demand.

This produces a global share of approximately 1.5% in 2025, consistent with the IEA's own reporting.


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### International Energy Agency – Energy and AI

Producer: International Energy Agency  
Published: 2025-06-16  
Retrieved on: 2025-11-07  
Retrieved from: https://www.iea.org/data-and-statistics/data-product/energy-and-ai  
License: © OECD/IEA 2024 (https://www.iea.org/terms)  

Citation: International Energy Agency (IEA), 'Energy and AI'. Published online at iea.org. Retrieved from: 'https://www.iea.org/data-and-statistics/data-product/energy-and-ai' [online resource]

### International Energy Agency – Energy and AI

Producer: International Energy Agency  
Published: 2026-04-16  
Retrieved on: 2026-04-27  
Retrieved from: https://www.iea.org/data-and-statistics/data-product/key-questions-on-energy-and-ai#data-set  
License: © OECD/IEA 2024 (https://www.iea.org/terms)  

Citation: International Energy Agency (IEA), 'Key Questions on Energy and AI'. Published online at iea.org. Retrieved from: 'https://www.iea.org/data-and-statistics/data-product/key-questions-on-energy-and-ai#data-set' [online resource]

### Ember – Yearly Electricity Data Europe

This dataset contains yearly electricity generation, capacity, emissions, imports and demand data for European countries.

You can find more about Ember's methodology in [this document](https://files.ember-energy.org/public-downloads/ember_electricity_data_methodology.pdf).

Producer: Ember  
Published: 2026-04-21  
Retrieved on: 2026-04-24  
Retrieved from: https://ember-energy.org/data/yearly-electricity-data/  
Direct download: https://files.ember-energy.org/public-downloads/europe_yearly_full_release_long_format.csv  
License: CC BY 4.0 (https://ember-energy.org/creative-commons/)  

Citation: Ember – Yearly Electricity Data Europe (2026).

Most of the data is taken from the European Commission's Eurostat annual data.

### Ember – Yearly Electricity Data

This dataset contains yearly electricity generation, capacity, emissions, import and demand data for over 200 geographies.

You can find more about Ember's methodology in [this document](https://files.ember-energy.org/public-downloads/ember_electricity_data_methodology.pdf).

Producer: Ember  
Published: 2026-04-21  
Retrieved on: 2026-04-24  
Retrieved from: https://ember-energy.org/data/yearly-electricity-data/  
Direct download: https://files.ember-energy.org/public-downloads/yearly_full_release_long_format.csv  
License: CC BY 4.0 (https://ember-energy.org/creative-commons/)  

Citation: Ember – Yearly Electricity Data (2026).

The data is collected from multi-country datasets (EIA, Eurostat, Energy Institute, UN) as well as national sources (e.g China data from the National Bureau of Statistics).

    