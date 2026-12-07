# Military spending as a share of GDP - Data package

This data package contains the data that powers the chart ["Military spending as a share of GDP"](https://ourworldindata.org/grapher/military-spending-as-a-share-of-gdp-sipri?v=1&csvType=full&useColumnShortNames=false) on the Our World in Data website.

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


### Military expenditure (% of GDP)
Total military expenditure divided by gross domestic product, expressed as a percentage.
Last updated: April 27, 2026  
Next expected update: April 2027  
Date range: 1949–2025  
Unit: % of GDP  
Source: Stockholm International Peace Research Institute (2026) – with minor processing by Our World in Data  

#### How to cite this data

Stockholm International Peace Research Institute (2026) – with minor processing by Our World in Data

#### What you should know about this data
This data includes military and civil personnel, operation and maintenance, procurement, military research and development, infrastructure, and aid. Civil defense and current expenditures for previous military activities are excluded.

#### How this data is described by its producers
Although the lack of sufficiently detailed data makes it difficult to apply a common definition of military expenditure on a worldwide basis, SIPRI has adopted a definition as a guideline. Where possible, SIPRI military expenditure data includes all current and capital expenditure on:
(a) the armed forces, including peacekeeping forces;
(b) defense ministries and other government agencies engaged in defense projects;
(c) paramilitary forces, when judged to be trained and equipped for military operations; and
(d) military space activities.
This should include expenditure on:
i. personnel, including:
a. salaries of military and civil personnel;
b. retirement pensions of military personnel, and;
c. social services for personnel;
ii. operations and maintenance;
iii. procurement;
iv. military research and development (R&D);
v. military infrastructure spending, including military bases; and
vi. military aid (in the military expenditure of the donor country).
SIPRI’s estimate of military aid includes financial contributions, training and operational costs, replacement costs of the military equipment stocks donated to recipients and payments to procure additional military equipment for the recipient. However, it does not include the estimated value of military equipment stocks donated.
Civil defense and current expenditures on previous military activities, such as veterans' benefits, demobilization, conversion and weapon destruction are excluded.
In practice it is not possible to apply this definition for all countries, and in many cases SIPRI is confined to using the national data provided. Priority is then given to the choice of a uniform definition over time for each country in order to achieve consistency over time, rather than to adjusting the figures for single years according to a common definition. In the light of these difficulties, military expenditure data is most appropriately used for comparisons over time, and may be less suitable for close comparison between individual countries. Reference should always be made, when comparing data for different countries, to the footnotes and special notes attached to the data for these countries, which indicate deviations from the SIPRI definition, where these are known.


### World region according to OWID
Regions defined by Our World in Data, which are used in OWID charts and maps.
Last updated: January 1, 2023  
Date range: 2023–2023  
Source: Our World in Data  

#### How to cite this data

Our World in Data


## Sources

These are the sources behind the data in this package. Each time series above names the ones it draws on in its citation.

### Stockholm International Peace Research Institute – SIPRI Military Expenditure Database

The SIPRI Military Expenditure Database contains consistent time series on the military spending of countries for the period 1949–2025. The database is updated annually, which may include updates to data for any of the years included in the database.

Military expenditure in local currency at current prices is presented according to both the financial year of each country and according to calendar year, calculated on the assumption that, where financial years do not correspond to calendar years, spending is distributed evenly through the year. Figures in constant (2024) and current US dollars, as a share of gross domestic product (GDP) and per capita are presented according to calendar year. Figures given as a share of government expenditure are presented according to financial year.

The availability of data varies considerably by country, but for a majority of countries that were independent at the time, data is available from at least the late 1950s. Estimates for regional military expenditure have been extended backwards depending on availability of data for countries in the region, but no estimates for total world military expenditure are available before 1988 due to the lack of data for the Soviet Union.

SIPRI military expenditure data is based on open sources only.

Producer: Stockholm International Peace Research Institute  
Published: 2026-04-27  
Retrieved on: 2026-04-27  
Retrieved from: https://www.sipri.org/databases/milex  
Direct download: https://www.sipri.org/sites/default/files/SIPRI-Milex-data-1949-2025_v1.2.xlsx  
License: SIPRI Terms and Conditions (https://www.sipri.org/about/terms-and-conditions)  

Citation: Information from the Stockholm International Peace Research Institute (SIPRI) Military Expenditure Database, https://doi.org/10.55163/CQGC9685

### Our World in Data – Regions

Producer: Our World in Data  

    