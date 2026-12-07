# Deaths in wars - Data package

This data package contains the data that powers the chart ["Deaths in wars"](https://ourworldindata.org/grapher/deaths-in-wars-project-mars?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website.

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


### Civil wars
Low estimate of the number of deaths in ongoing conventional civil wars that year..
Last updated: September 21, 2023  
Date range: 1800–2011  
Unit: deaths  
Source: Jason Lyall, Project Mars (2020) – with major processing by Our World in Data  

#### How to cite this data

Jason Lyall, Project Mars (2020) – with major processing by Our World in Data

#### What you should know about this data
- A civil war is defined by [Project Mars](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/DUO7IE) as a conflict between combatants that were previously part of the same state, but now at least one seeks control or secession. It is fought with differentiated militaries and clear frontlines and causes at least 500 deaths over its duration.
- If a war lasted more than one year, we distributed its deaths evenly across years.
- Project Mars identifies war deaths based on contemporary sources and academic research.
- Project Mars considers the 1982-1984 war in Lebanon and the Afghan War from 1996-2001 to have had elements of both an interstate and a civil war. We have treated them overall as interstate wars to make our charts simpler.
- The conflict-level data by Project Mars cannot be neatly mapped to individual countries, which is why we only present aggregated data for the world and world regions.


### Interstate wars
Low estimate of the number of deaths in ongoing conventional interstate wars that year..
Last updated: September 21, 2023  
Date range: 1800–2011  
Unit: deaths  
Source: Jason Lyall, Project Mars (2020) – with major processing by Our World in Data  

#### How to cite this data

Jason Lyall, Project Mars (2020) – with major processing by Our World in Data

#### What you should know about this data
- An interstate war is defined by [Project Mars](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/DUO7IE) as a conflict between states with differentiated militaries and clear frontlines that causes at least 500 deaths over its duration.
- If a war lasted more than one year, we distributed its deaths evenly across years.
- Project Mars identifies war deaths based on contemporary sources and academic research.
- Project Mars considers the 1982-1984 war in Lebanon and the Afghan War from 1996-2001 to have had elements of both an interstate and a civil war. We have treated them overall as interstate wars to make our charts simpler.
- The conflict-level data by Project Mars cannot be neatly mapped to individual countries, which is why we only present aggregated data for the world and world regions.


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### Jason Lyall – Project Mars

Project Mars. This dataset records new data on 229 unique belligerents in 252 conventional wars fought between 1800 and 2011. Project Mars introduces new data about these belligerents, including their level of prewar military inequality, and new measures of battlefield performance, including desertion, defection, and fratricidal violence. The latest version is Version 1.1. (2022-02-08).

You can find more details on the dataset in its notes at https://web.archive.org/web/20230717140532/https://dataverse.harvard.edu/file.xhtml?fileId=5857673&version=2.0

Producer: Jason Lyall  
Published: 2020-10-26  
Retrieved on: 2023-09-21  
Retrieved from: https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/DUO7IE  
Direct download: https://dataverse.harvard.edu/api/access/datafile/5857675  
License: Public Domain (https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/DUO7IE)  

Citation: Lyall, Jason. Divided Armies: Inequality and Battlefield Performance in Modern War (Princeton, NJ: Princeton University Press, 2020)

    