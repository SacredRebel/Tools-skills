# data sources

Check the owner's own map and zoning project first. Then, by need (catalog ids in brackets):

| Need | Source | Coverage and cost |
|---|---|---|
| Streets, shops, buildings | OpenStreetMap, osmnx, Overture Maps | worldwide, free, shop data can be incomplete |
| Parcels and zoning | county or municipal open data; Regrid | varies; Regrid is paid and mostly US |
| Population and households | national census (US Census with censusdis) | free; newest year lags |
| Household spending | national spending surveys (US BLS Consumer Expenditure) | averages, not your street |
| Permits and planned projects | city open data portals, planning agendas | patchy; verify each item |
| Terrain and lidar | USGS 3DEP (US) or national equivalent | free where published |
| Flood and hazard | official national or provincial hazard maps | never substitute a drawing for the official map |

## Rule
Record source, date and licence beside every file in `properties/<name>/sources.md`. Check a site's terms before scraping it.
