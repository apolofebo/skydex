# Test plan, frozen before any tilt was computed in this study

Frozen 2026-12-25 (UTC time in PLAN.sha256). Anything changed later goes in DEVIATIONS.md with the reason.

## Question
Siraj, Chyba and Tremaine (2025, MNRAS 543 L27) kept 46 objects between 80 and 400 au and found their mean plane tilted by about 15 degrees (node about 120 degrees, 2.7 sigma) against the invariable plane of the known planets. They suggest an unseen planet, "Planet Y". Is the tilt a property of the distant belt, or only of the 46 objects that were kept?

## What was known before this plan
- An earlier quick look (same project, scratch quality, no resonance sorting): 45 of the 46 gave 13 degrees at 97 percent; 166 other objects with at least 3 oppositions gave 1.2 degrees, not significant. So the direction of the answer for part of the sample is NOT blind.
- Published re-tests: Vaatainen (Zenodo 23296658) and Qin and Li (Zenodo 25174174) use the paper's own 46 objects. Neither uses the objects the paper left out nor the discoveries of 2026.
- In this study so far only counts were made: 534 objects have a nominal barycentric a of 80 to 400 au and q above 30 au: 46 in the paper, 270 designated by 14 May 2025 but not kept, 218 designated later. No tilt, pole or direction statistic was computed.

## Sample
- All objects in JPL SBDB or the MPC distant-object list on 24-25 Dec 2026. Public data only.
- Barycentric a 80 to 400 au and q above 30 au (the paper's cuts).
- Orbit quality from the covariance (JPL, or MPC where JPL has none): pole error (rms) below 1 degree, and at least 90 percent of the clones inside the a and q limits.
- Groups. A: the paper's 46. B: designated by 14 May 2025, not kept. C: designated later. B+C shares no object with the claim.

## Resonance sorting, no choice by hand
The paper's own tool (SBDynT, Volk and Malhotra) on every object: best fit plus 90 clones from the covariance. p = fraction of clones called resonant.
Main analysis: mixture likelihood L = (1-p) f(pole | tilted plane) + p f(pole | invariable plane). Resonant objects then count for neither side, uncertain ones count in part, and no threshold is needed.
Also reported: (a) the paper's rule, 0 resonant clones; (b) every threshold from 0 to all; (c) all objects without sorting.

## Statistic
The paper's likelihood: pole J given sky position r, f proportional to exp(gamma m.J) / I0(gamma sin(m,r)); maximise over m and gamma. Null: invariable plane (i 1.579, node 107.58 degrees).
Position r: direction from the barycentre at discovery, because that is where the search acted. The version with positions of today is reported too.

## Main p-values: the mirror test
At fixed position r, each orbit has a mirror twin about a plane with pole m0: same place, same inclination to that plane, but sinking instead of climbing. If the belt is symmetric about m0, both twins are equally likely to be found, wherever the surveys looked. So the p-value comes from swapping each object with its twin at random (20,000 times) and refitting. It needs no model of the surveys or of the inclinations. The same test is applied with m0 = invariable plane and with m0 = the claimed plane (15, 120).

## Decision rule (B+C, 80 to 400 au, mixture likelihood, discovery positions)
- NOT CONFIRMED if the claimed plane is rejected with p < 0.0027 and the invariable plane is accepted with p > 0.05.
- CONFIRMED if the invariable plane is rejected with p < 0.01 and the best plane is within the paper's 2 sigma region.
- Otherwise UNDECIDED.
The power of this rule is computed first, from drawn orbits at the real positions with the claimed tilt and with no tilt.

## Secondary, always reported whatever they show
1. Reproduce the paper with its 46 objects.
2. B alone, C alone, A+B+C; bins 80-200, 200-400 and 50-80 au.
3. How often do 46 objects drawn at random from the pool show a tilt as strong as the published one?
4. Fraction of climbing objects against longitude: 50 percent everywhere for no tilt, a wave for a tilt.
5. 95 percent upper limit on a tilt in the claimed direction.
6. Control of the method: 50 to 80 au, where the paper itself finds no tilt.
7. Does leaving out resonant objects matter physically? Integrate kept and left-out objects with the paper's example planet (0.1 Earth mass, a 130, q 120 au, i 10 degrees) and compare how both groups tilt.
8. Sensitivity: quality limits (0.5 to 3 degrees, 50 to 95 percent), JPL only, objects with arcs above one year.

## Second claim: the lined-up long axes behind Planet Nine
Siraj, Chyba and Tremaine (2025 ApJ 978 139; 2026 ApJ, doi 10.3847/1538-4357/ae6586): a above 160 au, q above 30 au, orbits stable or metastable over 4 Gyr. Their significance went from 2.8 sigma (21 objects) to 1.6 sigma (25 objects).
The same mirror idea holds: at a fixed place and distance an orbit is as likely to be found inbound as outbound, so swapping inbound and outbound gives an exact p-value.
Test: same criteria, all public objects of December 2026. Report the published lists, the new objects alone and all together. New objects alone support clustering if p < 0.05 in the published direction (151 degrees); with few new objects the answer may be "undecided", and that will be said.

## Fairness
The authors gave a physical reason for leaving out resonant objects (their null model is secular theory), wrote themselves that relaxing the limit slightly raises the significance and relaxing it further lowers it, and wrote that the signal could fade as the sample grows. This will be stated in the entry. This test can show that the evidence for the tilt is gone; it cannot show that no planet exists.
