const prices6410=FACTION_PRICES.adeptus_mechanicus;
const enhancements6410=FACTION_ENHANCEMENTS.adeptus_mechanicus;
function basePrice64101(id,models,ordinal){return factionBasePrice('adeptus_mechanicus',id,models,ordinal)}
function catalogPrices64101(id){return factionCatalogPrices('adeptus_mechanicus',id,s.army.filter(a=>a.id===id).length+1)}
