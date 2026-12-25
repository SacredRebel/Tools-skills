---
name: property-growth-hotspots
description: Find neighbourhoods where demand for homes is growing faster than new supply, and show price scenarios without pretending to forecast.
---
# Growth hotspots

Method seen in a reel by @noi.cre ("2x property value?"). Their prompts are gated and were not seen.

## Inputs
`areas.csv`: `name,new_residents,household_size,new_jobs,jobs_living_here_share,homes_permitted`, over the same years, each with a source.

## Process
1. Research approved and funded projects, employers, population and permits. Mark each as proposed, approved or built.
2. `python hotspots.py areas.csv`
3. Put the areas and projects on a map with a year slider (see `../../_shared/toolbox.md`).
4. Show three price scenarios. State the yearly rate each one assumes.

## The model
Households wanted = new residents / household size + new jobs x share living there. Gap = households wanted - homes permitted. Doubling in 5 years needs 14.9% a year, which is exceptional.

## Outputs
Areas ranked by gap, scenarios, and a list of things to verify.

## Check
No forecast and no guarantee. Never rank areas by who lives there (`../../_shared/honesty.md`).
