# Learning-adjusted years of schooling among children - Data package

This data package contains the data that powers the chart ["Learning-adjusted years of schooling among children"](https://ourworldindata.org/grapher/years-of-schooling?v=1&csvType=full&useColumnShortNames=false&level=all&metric_type=learning_adjusted_years_schooling&sex=both) on the Our World in Data website. It was downloaded on October 24, 2026.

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


### Learning-adjusted years of schooling
Learning-adjusted years of schooling combine the quantity and quality of education into one metric, accounting for the fact that similar durations of schooling can yield different learning outcomes.
Last updated: September 8, 2025  
Next expected update: November 2026  
Date range: 2010–2020  
Unit: years  
Source: World Bank based on methodology in Filmer et al. (2018) – processed by Our World in Data  

#### How to cite this data

World Bank based on methodology in Filmer et al. (2018) – processed by Our World in Data

#### What you should know about this data
- This indicator combines the quantity and quality of education into a single measure.
- It shows how many years of schooling in a high-performing system are equivalent to the education a student receives in their country.
- The calculation multiplies expected years of schooling by a learning adjustment factor based on international test performance.
- Countries are compared against a benchmark for advanced learning; higher-performing countries get higher adjustments, and lower-performing ones get lower adjustments.
- It captures both access to schooling and learning effectiveness, showing whether students spend time in school productively.

#### How this data is described by its producers
**Definition:** Learning-adjusted years of school are calculated by multiplying the estimates of expected years of school by the ratio of most recent harmonized test scores to 625.


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### World Bank Gender Statistics

The World Bank Gender Statistics dataset provides a comprehensive range of gender-related indicators grouped by various topics. These indicators are categorized under different themes such as education, employment and time use, entrepreneurship, environment, health, leadership, norms and decision-making, technology, violence, and contextual information. Each category contains numerous specific indicators, covering a wide range of issues such as literacy rates, employment by sector, legal rights, health statistics, and more. This dataset offers detailed information and insights into various aspects of gender disparity and equality across different regions and countries.

Producer: World Bank Gender Statistics  
Published: 2025  
Retrieved on: 2025-09-08  
Retrieved from: https://genderdata.worldbank.org/en/home  
Direct download: https://databank.worldbank.org/data/download/Gender_Stats_CSV.zip  
License: CC BY 4.0 (https://datacatalog.worldbank.org/public-licenses#cc-by)  

Citation: World Bank Gender Statistics, World Bank, 2025. Licence: CC BY 4.0.

    