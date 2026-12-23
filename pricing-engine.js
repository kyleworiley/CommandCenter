function factionBasePrice(faction,id,models,ordinal=1){return FACTION_PRICES[faction]?.[id]?.tiers.filter(t=>t.from<=ordinal).at(-1)?.sizes[models]}
function factionCatalogPrices(faction,id,ordinal=1){return Object.keys(FACTION_PRICES[faction]?.[id]?.tiers[0]?.sizes||{}).map(models=>({unit_id:id,models:Number(models),points:factionBasePrice(faction,id,models,ordinal)}))}
