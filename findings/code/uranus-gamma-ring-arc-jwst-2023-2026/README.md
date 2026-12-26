# Code for the rippled arc in the gamma ring of Uranus

Quick check (plain Python, a few seconds): `python3 check_arc.py`. It reads `gamma_waves.csv` and prints, for six dates, the share of the short-wave power inside the arc, the chance of such a share, and the shift of the two wave families against 2 February 2025.

| File | Content |
|---|---|
| `gamma_waves.csv` | Height, phase and error of the gamma ring waves with 12 to 60 crests at six dates, in the frame turning with the ring (1147.33 degrees a day) |
| `planet_limits.csv` | 95 percent limits on waves driven by oscillations of the planet in rings 6, 5, 4, alpha and beta |
| `moon_limits_5sets.csv` | Limits on unseen moons from a pattern shared by all rings |
| `pipeline/` | Fits of the ring waves at each date (`st`, `gram`, `setsum`: 2023 and 2024; `ext`, `lk`, `sol`: 2025 and 2026), the arc (`arc24`, `lagfit`), the self-gravity law (`law`, `law2`, `hold`), products (`quad`), planet and moon searches (`planet`, `moon5`) |
| `check_images/` | Separate check that starts from the images and uses no wave list |
| `check_theory/` | Separate check of the theory, the fit and the products |

The scripts in the three folders record what was done. They expect our working folders and the reduced images, so they do not run as they are.
Images: MAST, JWST programmes 2739, 2768, 6379, 8975 and 9482, NIRCam.
