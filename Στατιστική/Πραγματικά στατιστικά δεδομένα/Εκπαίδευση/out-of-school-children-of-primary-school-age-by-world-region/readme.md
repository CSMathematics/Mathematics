# Primary-school-age children who are out of school by world region - Data package

This data package contains the data that powers the chart ["Primary-school-age children who are out of school by world region"](https://ourworldindata.org/grapher/out-of-school-children-of-primary-school-age-by-world-region?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website. It was downloaded on October 24, 2026.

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


### Out-of-school children of primary school age
Children in the official primary school age range who are not enrolled in either primary or secondary education.
Last updated: May 12, 2026  
Next expected update: May 2027  
Date range: 1970–2025  
Unit: children  
Source: UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data  

#### How to cite this data

UNESCO Institute for Statistics (2026) – with minor processing by Our World in Data

#### What you should know about this data
- Many children and adolescents around the world are not in school, even though they are old enough to be. This indicator shows how many are missing out on education at each stage of the system.
- It measures the number of individuals in the official age range for a given level of education who are not enrolled at that level or in any higher level.
- These children or adolescents may have never entered school, may have dropped out, or may be starting later than expected.
- The indicator is calculated by subtracting the number of enrolled individuals in a specific age group from the total population of that group, and expressing the result as a percentage.
- High out-of-school rates signal barriers to access — such as poverty, gender inequality, location, or limited availability of schools — and highlight where more targeted support is needed.
- The data comes from administrative school enrollment records and household surveys, which provide age-specific insights when compared to population estimates.
- As with all education data, results should be interpreted carefully. Differences in how enrollment is defined, inconsistencies in age reporting, and timing of data collection (such as during holidays or late in the school year) can affect accuracy.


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

    