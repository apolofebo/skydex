# How the line templates and line profiles for the Keck spectra were computed (Korg.jl 1.3, 1D MARCS, LTE).
#   julia keck_models.jl <Teff> <logg> <CH line list> <output folder>
# CH line list: Masseron et al. 2014, A&A 571, A47 (fixed-width ASCII table). Lines whose upper level falls
# apart at once (code 900) are left out, because the real lines are smeared out and never seen.
# Each model has hydrogen, helium and ONE more element, so 1 - flux / flux(no metals) is that element's own absorption.
# keck_templates.csv holds the iron and CH results smoothed to 9 km/s and sampled every 2.6 km/s,
# keck_profiles.csv the strongest single lines smoothed to 8 km/s.
using Korg, NPZ, Printf

teff, logg = parse(Float64, ARGS[1]), parse(Float64, ARGS[2])
chfile, out = ARGS[3], ARGS[4]
mkpath(out)

ch = Korg.Species("CH")
lines = [l for l in Korg.get_VALD_solar_linelist() if 3820e-8 < l.wl < 5450e-8 && l.species != ch]
for s in eachline(chfile)
    length(s) < 60 && continue
    wavelength = parse(Float64, s[1:10]) * 10                       # air, Angstrom
    3820 < wavelength < 4500 || continue
    occursin("12", s[60:min(75, end)]) || continue                  # carbon-12 only
    occursin(" 900 ", s[60:end]) && continue
    loggf = parse(Float64, s[11:17])
    elow = min(abs(parse(Float64, s[23:32])), abs(parse(Float64, s[38:48]))) * 1.239841984e-4
    push!(lines, Korg.Line(Korg.air_to_vacuum(wavelength * 1e-8), loggf, ch, elow, 1e9))
end
sort!(lines, by=l -> l.wl)

atmosphere = Korg.interpolate_marcs(teff, logg, Korg.format_A_X(-5.0, -4.6))
windows = [(3835.0 + 250k, 4085.0 + 250k) for k in 0:5]
vmic = teff < 6000 ? 1.0 : 1.5                                      # km/s

function spectrum(abundances)
    A = Korg.format_A_X(-9.0, -9.0, abundances)                     # everything else switched off
    vcat([Korg.synthesize(atmosphere, lines, A, (a, b, 0.01); vmic=vmic,
                          electron_number_density_warn_threshold=Inf).flux for (a, b) in windows]...)
end

bare = spectrum(Dict{String,Float64}())
for (element, levels) in ("Fe" => -6.5:0.5:-3.0, "Mg" => -6.5:0.5:-3.0, "Ca" => -6.5:0.5:-3.0, "C" => -3.5:0.5:-1.5)
    for x in levels
        npzwrite(@sprintf("%s/%s_%.1f.npy", out, element, x), 1 .- spectrum(Dict(element => x)) ./ bare)
    end
end
