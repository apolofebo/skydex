from gq import q
print(q("SELECT source_id,ra,dec,phot_g_mean_mag AS g,bp_rp,parallax,parallax_error,pmra,pmdec,ruwe,DISTANCE(POINT(ra,dec),POINT(134.272844,-37.413980))*3600 AS sep FROM gaiadr4.gaia_source WHERE 1=CONTAINS(POINT(ra,dec),CIRCLE(134.272844,-37.413980,0.02)) AND phot_g_mean_mag<20.5",'near.csv')[:6000])
print(q("SELECT * FROM gaiadr4.gaia_source WHERE source_id=5622490972222910080",'src.csv')[-3000:])
print(q("SELECT * FROM gaiadr4.vari_planetary_transit WHERE source_id=5622490972222910080",'vpt.csv'))
