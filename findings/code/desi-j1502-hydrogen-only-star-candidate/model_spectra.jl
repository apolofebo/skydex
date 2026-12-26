# Model spectra behind calcium_curves.csv (Korg.jl 1.3, 1D MARCS atmospheres, LTE).
# Usage: julia -t auto model_spectra.jl <CH line list from Masseron et al. 2014, chm.asc> <output directory>
# The spectra were smoothed to DESI's resolution, divided by the same running mean as the
# data, and passed through calcium_k() in measure.py to give the curves.
using Korg, NPZ, Printf

ch_file, outdir = ARGS
lines = Korg.get_VALD_solar_linelist()
ch = Korg.Species("CH")
lines = [l for l in lines if l.species != ch && 3780e-8 < l.wl < 5440e-8]
for s in eachline(ch_file)                       # 12CH only
    length(s) < 60 && continue
    w = parse(Float64, s[1:10]) * 10
    (3790 < w < 5430 && occursin("12", s[60:min(75, end)])) || continue
    e1, e2 = abs(parse(Float64, s[23:32])), abs(parse(Float64, s[38:48]))
    push!(lines, Korg.Line(Korg.air_to_vacuum(w * 1e-8), parse(Float64, s[11:17]), ch,
                           min(e1, e2) * 1.239841984e-4, 1e9))
end
sort!(lines, by = l -> l.wl)
mkpath(outdir)

grid = [(T, g, fe, c) for T in 4500:250:7000, g in (2.0, 3.0, 3.5, 4.0, 4.5, 5.0),
        fe in (-2.0, -2.5, -3.0, -3.5, -4.0, -4.5, -5.0, -5.5, -6.0, -7.0), c in (0.0, 1.0, 2.0)]
Threads.@threads :greedy for (T, g, fe, c) in vec(grid)
    out = joinpath(outdir, @sprintf("%d_%.1f_%.1f_%.1f.npy", T, g, fe, c))
    isfile(out) && continue
    abundances = Korg.format_A_X(fe, fe + 0.4, Dict("C" => fe + c))
    # The atmosphere grid ends at [Fe/H] = -5; below that only the line strengths change.
    a_atm = Korg.format_A_X(max(fe, -5.0), max(fe, -5.0) + 0.4)
    try
        atm = Korg.interpolate_marcs(float(T), g, a_atm)
        s = Korg.synthesize(atm, lines, abundances, (3800.0, 5420.0, 0.05);
                            vmic = g < 3 ? 2.0 : 1.5, hydrogen_lines = true)
        npzwrite(out, Float32.(s.flux ./ 1e13))
    catch err
        @warn "no model" T g fe c err
    end
end
