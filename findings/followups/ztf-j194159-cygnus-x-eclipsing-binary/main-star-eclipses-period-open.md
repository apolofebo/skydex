---
parent: ztf-j194159-cygnus-x-eclipsing-binary
id: main-star-eclipses-period-open
title: "Confirmed in ZTF images and TESS: the bright central star eclipses. 2.070 days is likely, but 1.035 days is not ruled out"
kind: follow-up
author: Avi Agola (@Phytonking), with Claude (Anthropic)
date: 2026-12-25
summary: "New photometry of 1,600 ZTF images and eight TESS sectors confirm the dips. The missing light sits on the bright central star, not on its catalogue neighbours. Two similar stars at 2.070 days fit well. At 1.035 days the companion must be very odd. One spectrum can decide."
reproduce:
  command: cd findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open && python3 cut.py && python3 phot.py && python3 period.py && python3 where.py && python3 tess.py && python3 oddeven.py && python3 second.py && python3 shape.py && python3 final.py
  files:
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/cut.py
      label: "Downloads the ZTF image cutouts"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/phot.py
      label: "Photometry of all stars in each cutout"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/period.py
      label: "Depth, width and timing of the two sets of dips"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/where.py
      label: "Position of the missing light"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/tess.py
      label: "TESS light from difference images"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/tesspix.py
      label: "Pixel photometry with a Gaia scene model"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/oddeven.py
      label: "TESS depths of the two sets"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/second.py
      label: "Search for a dip half-way between the main ones"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/shape.py
      label: "Two physical models with tides"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/loss.py
      label: "Light hidden in an eclipse"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/final.py
      label: "Masses, speeds and folded points"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/phot.csv
      label: "ZTF photometry"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/tess_raw.csv
      label: "TESS light and four control places"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/folded.csv
      label: "Plotted points"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/period.json
      label: "Dip comparison"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/where.json
      label: "Position results"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/second.json
      label: "Half-way dip results"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/shape.json
      label: "Model results"
    - path: findings/followups/ztf-j194159-cygnus-x-eclipsing-binary/code/main-star-eclipses-period-open/final.json
      label: "Masses and speeds"
  data_inputs: "ZTF science images (IRSA); TESScut full-frame images of sectors 14, 40, 41, 54, 55, 74, 75 and 81; Pan-STARRS DR1 and Gaia DR3 positions"
plot:
  mode: scatter
  x_label: "Part of the 2.070-day cycle"
  y_label: "Brightness (1 = no eclipse)"
  series:
    - label: "ZTF r"
      color: "#dc2626"
      style: points
      points:
        - [-0.245, 1.0163]
        - [-0.232, 0.9949]
        - [-0.212, 0.9977]
        - [-0.187, 1.007]
        - [-0.17, 1.014]
        - [-0.149, 1.0092]
        - [-0.132, 1.0128]
        - [-0.115, 0.9969]
        - [-0.089, 0.9971]
        - [-0.074, 1.0121]
        - [-0.052, 1.0012]
        - [-0.031, 0.9314]
        - [-0.01, 0.8398]
        - [0.011, 0.8411]
        - [0.027, 0.9596]
        - [0.051, 0.9761]
        - [0.071, 0.9885]
        - [0.087, 0.9805]
        - [0.107, 1.0112]
        - [0.129, 0.9926]
        - [0.15, 1.0043]
        - [0.174, 0.9984]
        - [0.19, 1.0066]
        - [0.208, 0.9802]
        - [0.229, 1.0102]
        - [0.249, 0.9901]
        - [0.27, 0.9973]
        - [0.293, 0.9975]
        - [0.31, 1.0037]
        - [0.328, 1.0095]
        - [0.35, 0.9948]
        - [0.372, 1.0018]
        - [0.393, 0.9961]
        - [0.41, 0.989]
        - [0.426, 0.9958]
        - [0.449, 1.0132]
        - [0.468, 0.9325]
        - [0.488, 0.8526]
        - [0.509, 0.8679]
        - [0.533, 0.9548]
        - [0.551, 0.9857]
        - [0.571, 0.99]
        - [0.592, 1.0057]
        - [0.613, 0.998]
        - [0.631, 0.9996]
        - [0.649, 1.0101]
        - [0.667, 1.0028]
        - [0.689, 1.0052]
        - [0.712, 0.9924]
        - [0.73, 1.0019]
        - [0.746, 0.9962]
    - label: "ZTF g"
      color: "#2563eb"
      style: points
      points:
        - [-0.245, 1.008]
        - [-0.228, 0.9936]
        - [-0.212, 0.9976]
        - [-0.189, 1.0118]
        - [-0.17, 1.0059]
        - [-0.149, 0.9983]
        - [-0.13, 1.0022]
        - [-0.108, 1.0102]
        - [-0.089, 1.0017]
        - [-0.074, 0.9991]
        - [-0.049, 0.9876]
        - [-0.031, 0.9242]
        - [-0.008, 0.8485]
        - [0.011, 0.8498]
        - [0.029, 0.9194]
        - [0.051, 0.99]
        - [0.069, 0.9984]
        - [0.091, 1.0061]
        - [0.11, 1.0103]
        - [0.128, 1.0092]
        - [0.151, 1.0226]
        - [0.169, 1.0284]
        - [0.192, 1.0145]
        - [0.21, 1.0144]
        - [0.229, 1.0326]
        - [0.249, 1.0137]
        - [0.269, 1.0378]
        - [0.291, 1.0136]
        - [0.308, 1.0038]
        - [0.33, 0.9954]
        - [0.35, 1.0126]
        - [0.37, 0.9955]
        - [0.391, 1.0096]
        - [0.409, 1.0068]
        - [0.431, 1.0012]
        - [0.452, 0.9853]
        - [0.472, 0.9176]
        - [0.49, 0.8454]
        - [0.514, 0.8437]
        - [0.529, 0.9269]
        - [0.552, 0.9987]
        - [0.569, 1.0003]
        - [0.588, 0.9911]
        - [0.61, 0.9984]
        - [0.63, 0.9986]
        - [0.647, 1.0176]
        - [0.669, 1.0069]
        - [0.691, 1.0086]
        - [0.711, 1.0095]
        - [0.729, 1.0063]
        - [0.744, 0.9607]
    - label: "Two similar stars, 2.070 d"
      color: "#111827"
      style: line
      points:
        - [-0.25, 1.0085]
        - [-0.245, 1.0085]
        - [-0.24, 1.0086]
        - [-0.235, 1.0086]
        - [-0.23, 1.0085]
        - [-0.225, 1.0085]
        - [-0.22, 1.0084]
        - [-0.215, 1.0083]
        - [-0.21, 1.0081]
        - [-0.205, 1.008]
        - [-0.2, 1.0078]
        - [-0.195, 1.0075]
        - [-0.19, 1.0073]
        - [-0.185, 1.007]
        - [-0.18, 1.0067]
        - [-0.175, 1.0064]
        - [-0.17, 1.0061]
        - [-0.165, 1.0057]
        - [-0.16, 1.0054]
        - [-0.155, 1.005]
        - [-0.15, 1.0046]
        - [-0.145, 1.0042]
        - [-0.14, 1.0038]
        - [-0.135, 1.0034]
        - [-0.13, 1.003]
        - [-0.125, 1.0025]
        - [-0.12, 1.0021]
        - [-0.115, 1.0017]
        - [-0.11, 1.0012]
        - [-0.105, 1.0008]
        - [-0.1, 1.0004]
        - [-0.095, 1.0]
        - [-0.09, 0.9996]
        - [-0.085, 0.9992]
        - [-0.08, 0.9988]
        - [-0.075, 0.9984]
        - [-0.07, 0.9981]
        - [-0.065, 0.9978]
        - [-0.06, 0.9975]
        - [-0.055, 0.9972]
        - [-0.05, 0.9969]
        - [-0.045, 0.9897]
        - [-0.04, 0.9743]
        - [-0.035, 0.9535]
        - [-0.03, 0.9294]
        - [-0.025, 0.9038]
        - [-0.02, 0.879]
        - [-0.015, 0.8568]
        - [-0.01, 0.8393]
        - [-0.005, 0.8283]
        - [-0.0, 0.8249]
        - [0.005, 0.8296]
        - [0.01, 0.8418]
        - [0.015, 0.8603]
        - [0.02, 0.8831]
        - [0.025, 0.9082]
        - [0.03, 0.9336]
        - [0.035, 0.9573]
        - [0.04, 0.9774]
        - [0.045, 0.9917]
        - [0.05, 0.997]
        - [0.055, 0.9972]
        - [0.06, 0.9975]
        - [0.065, 0.9978]
        - [0.07, 0.9982]
        - [0.075, 0.9985]
        - [0.08, 0.9989]
        - [0.085, 0.9993]
        - [0.09, 0.9997]
        - [0.095, 1.0001]
        - [0.1, 1.0005]
        - [0.105, 1.0009]
        - [0.11, 1.0013]
        - [0.115, 1.0017]
        - [0.12, 1.0022]
        - [0.125, 1.0026]
        - [0.13, 1.003]
        - [0.135, 1.0034]
        - [0.14, 1.0039]
        - [0.145, 1.0043]
        - [0.15, 1.0047]
        - [0.155, 1.0051]
        - [0.16, 1.0054]
        - [0.165, 1.0058]
        - [0.17, 1.0062]
        - [0.175, 1.0065]
        - [0.18, 1.0068]
        - [0.185, 1.0071]
        - [0.19, 1.0073]
        - [0.195, 1.0076]
        - [0.2, 1.0078]
        - [0.205, 1.008]
        - [0.21, 1.0082]
        - [0.215, 1.0083]
        - [0.22, 1.0084]
        - [0.225, 1.0085]
        - [0.23, 1.0085]
        - [0.235, 1.0086]
        - [0.24, 1.0085]
        - [0.245, 1.0085]
        - [0.25, 1.0084]
        - [0.255, 1.0083]
        - [0.26, 1.0082]
        - [0.265, 1.008]
        - [0.27, 1.0078]
        - [0.275, 1.0076]
        - [0.28, 1.0074]
        - [0.285, 1.0071]
        - [0.29, 1.0068]
        - [0.295, 1.0065]
        - [0.3, 1.0061]
        - [0.305, 1.0057]
        - [0.31, 1.0053]
        - [0.315, 1.0049]
        - [0.32, 1.0045]
        - [0.325, 1.004]
        - [0.33, 1.0035]
        - [0.335, 1.003]
        - [0.34, 1.0025]
        - [0.345, 1.002]
        - [0.35, 1.0015]
        - [0.355, 1.0009]
        - [0.36, 1.0004]
        - [0.365, 0.9998]
        - [0.37, 0.9993]
        - [0.375, 0.9987]
        - [0.38, 0.9982]
        - [0.385, 0.9977]
        - [0.39, 0.9971]
        - [0.395, 0.9966]
        - [0.4, 0.9961]
        - [0.405, 0.9956]
        - [0.41, 0.9951]
        - [0.415, 0.9946]
        - [0.42, 0.9941]
        - [0.425, 0.9937]
        - [0.43, 0.9933]
        - [0.435, 0.9929]
        - [0.44, 0.9925]
        - [0.445, 0.9921]
        - [0.45, 0.9918]
        - [0.455, 0.9854]
        - [0.46, 0.9713]
        - [0.465, 0.9526]
        - [0.47, 0.9311]
        - [0.475, 0.9089]
        - [0.48, 0.8877]
        - [0.485, 0.8692]
        - [0.49, 0.8548]
        - [0.495, 0.8459]
        - [0.5, 0.8432]
        - [0.505, 0.8469]
        - [0.51, 0.8567]
        - [0.515, 0.8717]
        - [0.52, 0.8908]
        - [0.525, 0.9122]
        - [0.53, 0.9344]
        - [0.535, 0.9556]
        - [0.54, 0.9738]
        - [0.545, 0.9869]
        - [0.55, 0.9919]
        - [0.555, 0.9922]
        - [0.56, 0.9925]
        - [0.565, 0.9929]
        - [0.57, 0.9933]
        - [0.575, 0.9938]
        - [0.58, 0.9942]
        - [0.585, 0.9947]
        - [0.59, 0.9951]
        - [0.595, 0.9956]
        - [0.6, 0.9961]
        - [0.605, 0.9967]
        - [0.61, 0.9972]
        - [0.615, 0.9977]
        - [0.62, 0.9983]
        - [0.625, 0.9988]
        - [0.63, 0.9994]
        - [0.635, 0.9999]
        - [0.64, 1.0005]
        - [0.645, 1.001]
        - [0.65, 1.0015]
        - [0.655, 1.0021]
        - [0.66, 1.0026]
        - [0.665, 1.0031]
        - [0.67, 1.0036]
        - [0.675, 1.0041]
        - [0.68, 1.0045]
        - [0.685, 1.005]
        - [0.69, 1.0054]
        - [0.695, 1.0058]
        - [0.7, 1.0062]
        - [0.705, 1.0065]
        - [0.71, 1.0068]
        - [0.715, 1.0071]
        - [0.72, 1.0074]
        - [0.725, 1.0077]
        - [0.73, 1.0079]
        - [0.735, 1.0081]
        - [0.74, 1.0082]
        - [0.745, 1.0084]
        - [0.75, 1.0084]
    - label: "Dim companion, 1.035 d"
      color: "#d97706"
      style: line
      points:
        - [-0.25, 0.9961]
        - [-0.245, 0.9961]
        - [-0.24, 0.9964]
        - [-0.235, 0.9969]
        - [-0.23, 0.9978]
        - [-0.225, 0.9989]
        - [-0.22, 1.0002]
        - [-0.215, 1.0014]
        - [-0.21, 1.0025]
        - [-0.205, 1.0033]
        - [-0.2, 1.0038]
        - [-0.195, 1.0042]
        - [-0.19, 1.0047]
        - [-0.185, 1.005]
        - [-0.18, 1.0054]
        - [-0.175, 1.0057]
        - [-0.17, 1.006]
        - [-0.165, 1.0063]
        - [-0.16, 1.0064]
        - [-0.155, 1.0065]
        - [-0.15, 1.0065]
        - [-0.145, 1.0064]
        - [-0.14, 1.0063]
        - [-0.135, 1.006]
        - [-0.13, 1.0056]
        - [-0.125, 1.0052]
        - [-0.12, 1.0047]
        - [-0.115, 1.004]
        - [-0.11, 1.0033]
        - [-0.105, 1.0025]
        - [-0.1, 1.0016]
        - [-0.095, 1.0007]
        - [-0.09, 0.9997]
        - [-0.085, 0.9986]
        - [-0.08, 0.9976]
        - [-0.075, 0.9965]
        - [-0.07, 0.9953]
        - [-0.065, 0.9942]
        - [-0.06, 0.9931]
        - [-0.055, 0.9921]
        - [-0.05, 0.9911]
        - [-0.045, 0.9882]
        - [-0.04, 0.9764]
        - [-0.035, 0.9578]
        - [-0.03, 0.9347]
        - [-0.025, 0.9093]
        - [-0.02, 0.8842]
        - [-0.015, 0.8623]
        - [-0.01, 0.8465]
        - [-0.005, 0.838]
        - [-0.0, 0.8361]
        - [0.005, 0.8386]
        - [0.01, 0.8479]
        - [0.015, 0.8646]
        - [0.02, 0.8869]
        - [0.025, 0.9122]
        - [0.03, 0.9375]
        - [0.035, 0.9602]
        - [0.04, 0.9781]
        - [0.045, 0.989]
        - [0.05, 0.9912]
        - [0.055, 0.9922]
        - [0.06, 0.9933]
        - [0.065, 0.9944]
        - [0.07, 0.9955]
        - [0.075, 0.9966]
        - [0.08, 0.9977]
        - [0.085, 0.9988]
        - [0.09, 0.9998]
        - [0.095, 1.0008]
        - [0.1, 1.0017]
        - [0.105, 1.0026]
        - [0.11, 1.0034]
        - [0.115, 1.0041]
        - [0.12, 1.0047]
        - [0.125, 1.0053]
        - [0.13, 1.0057]
        - [0.135, 1.006]
        - [0.14, 1.0063]
        - [0.145, 1.0065]
        - [0.15, 1.0065]
        - [0.155, 1.0065]
        - [0.16, 1.0064]
        - [0.165, 1.0062]
        - [0.17, 1.006]
        - [0.175, 1.0057]
        - [0.18, 1.0054]
        - [0.185, 1.005]
        - [0.19, 1.0046]
        - [0.195, 1.0042]
        - [0.2, 1.0038]
        - [0.205, 1.0033]
        - [0.21, 1.0024]
        - [0.215, 1.0013]
        - [0.22, 1.0]
        - [0.225, 0.9988]
        - [0.23, 0.9977]
        - [0.235, 0.9969]
        - [0.24, 0.9963]
        - [0.245, 0.9961]
        - [0.25, 0.9961]
        - [0.255, 0.9961]
        - [0.26, 0.9964]
        - [0.265, 0.9969]
        - [0.27, 0.9978]
        - [0.275, 0.9989]
        - [0.28, 1.0002]
        - [0.285, 1.0014]
        - [0.29, 1.0025]
        - [0.295, 1.0033]
        - [0.3, 1.0038]
        - [0.305, 1.0042]
        - [0.31, 1.0047]
        - [0.315, 1.005]
        - [0.32, 1.0054]
        - [0.325, 1.0057]
        - [0.33, 1.006]
        - [0.335, 1.0063]
        - [0.34, 1.0064]
        - [0.345, 1.0065]
        - [0.35, 1.0065]
        - [0.355, 1.0064]
        - [0.36, 1.0063]
        - [0.365, 1.006]
        - [0.37, 1.0056]
        - [0.375, 1.0052]
        - [0.38, 1.0047]
        - [0.385, 1.004]
        - [0.39, 1.0033]
        - [0.395, 1.0025]
        - [0.4, 1.0016]
        - [0.405, 1.0007]
        - [0.41, 0.9997]
        - [0.415, 0.9987]
        - [0.42, 0.9976]
        - [0.425, 0.9965]
        - [0.43, 0.9954]
        - [0.435, 0.9942]
        - [0.44, 0.9932]
        - [0.445, 0.9921]
        - [0.45, 0.9911]
        - [0.455, 0.9883]
        - [0.46, 0.9765]
        - [0.465, 0.958]
        - [0.47, 0.9349]
        - [0.475, 0.9095]
        - [0.48, 0.8844]
        - [0.485, 0.8625]
        - [0.49, 0.8466]
        - [0.495, 0.8381]
        - [0.5, 0.8361]
        - [0.505, 0.8386]
        - [0.51, 0.8478]
        - [0.515, 0.8644]
        - [0.52, 0.8867]
        - [0.525, 0.9119]
        - [0.53, 0.9372]
        - [0.535, 0.96]
        - [0.54, 0.978]
        - [0.545, 0.989]
        - [0.55, 0.9912]
        - [0.555, 0.9922]
        - [0.56, 0.9933]
        - [0.565, 0.9944]
        - [0.57, 0.9955]
        - [0.575, 0.9966]
        - [0.58, 0.9977]
        - [0.585, 0.9988]
        - [0.59, 0.9998]
        - [0.595, 1.0008]
        - [0.6, 1.0017]
        - [0.605, 1.0026]
        - [0.61, 1.0034]
        - [0.615, 1.0041]
        - [0.62, 1.0047]
        - [0.625, 1.0052]
        - [0.63, 1.0057]
        - [0.635, 1.006]
        - [0.64, 1.0063]
        - [0.645, 1.0065]
        - [0.65, 1.0065]
        - [0.655, 1.0065]
        - [0.66, 1.0064]
        - [0.665, 1.0062]
        - [0.67, 1.006]
        - [0.675, 1.0057]
        - [0.68, 1.0054]
        - [0.685, 1.005]
        - [0.69, 1.0046]
        - [0.695, 1.0042]
        - [0.7, 1.0038]
        - [0.705, 1.0033]
        - [0.71, 1.0024]
        - [0.715, 1.0013]
        - [0.72, 1.0]
        - [0.725, 0.9988]
        - [0.73, 0.9977]
        - [0.735, 0.9969]
        - [0.74, 0.9963]
        - [0.745, 0.9961]
        - [0.75, 0.9961]
evidence:
  - label: "Dips"
    value: "confirmed: 17% deep in ZTF r and g, and seen in TESS"
  - label: "Which star"
    value: "the bright central one, within 0.15 arcsec; the neighbours at 1.2 and 2.1 arcsec are 15 or more sigma off"
  - label: "Two sets of dips"
    value: "equal: depths differ by 0.018 +/- 0.015 (r) and -0.004 +/- 0.015 (g)"
  - label: "Period if the stars are similar"
    value: "2.069976 +/- 0.000004 d"
  - label: "Period if one star is dim"
    value: "1.034988 d; needs a companion of 4% to 11% of the mass but 35% to 47% of the size"
  - label: "Deciding test"
    value: "the main star moves at 80 to 170 km/s (2.070 d) or 8 to 28 km/s (1.035 d)"
---

The entry found repeating dips in ZTF's ready-made light curves. It left two questions open: which star in the crowded spot dims, and is the period 1.035 or 2.070 days? I went back to the ZTF images and added TESS.

## Findings

**The dips are real.** I downloaded 1,615 small ZTF images and measured the brightness of the star myself, against 11 to 12 stars around it. The dips are there in both colours, about 17% deep. TESS shows them too, in eight sectors taken from 2019 to 2024. Four other places in the TESS images, treated the same way, show nothing.

**The bright central star is the one that eclipses.** I subtracted images taken in eclipse from clear images of similar sharpness. What is left is the missing light.

| Star | Distance from the missing light, r images | g images |
|---|---|---|
| Central star (Pan-STARRS r = 18.1) | 0.7 sigma | 2.4 sigma |
| Gaia neighbour at 1.2 arcsec | 15 sigma | 22 sigma |
| Gaia neighbour at 2.1 arcsec | 27 sigma | 36 sigma |
| Star at 5.7 arcsec | 70 sigma | 94 sigma |

The missing light lies 0.07 arcsec (r) and 0.15 arcsec (g) from the central star. The entry calls the source unresolved, because Gaia DR4 lists only faint sources here. Pan-STARRS shows one dominant star of magnitude 18.1 at this spot, in 56 detections. That is the star to follow.

**The two sets of dips are the same.** If the period is 2.070 days, the dips alternate between two stars. They could then differ a little.

| | First set | Second set | Difference |
|---|---|---|---|
| Depth in r | 0.175 | 0.158 | 0.018 +/- 0.015 |
| Depth in g | 0.176 | 0.180 | -0.004 +/- 0.015 |
| Spacing from exactly half | | | -2 +/- 5 minutes |

TESS gives a difference of 2.2 sigma, which is not enough. So a comparison of the dips cannot settle the period, as the entry says.

**Both periods can be made to fit.** I fitted two physical models to 1,407 ZTF points. Both include the tidal wave that close stars must show.

| | Two similar stars, 2.070 d | Dim companion, 1.035 d |
|---|---|---|
| Misfit | 1,369 | 1,363 |
| Star radii / separation | 0.19 and 0.17 | 0.43 and 0.17 |
| Companion mass / main star mass | 0.7 to 1.4 (set by me) | 0.04 to 0.11 |
| For a main star of 1.5 suns | radii of 1.9 and 1.7 suns | companion of 0.1 suns of mass and 0.84 suns of radius |

The dim-companion model fits slightly better, but not by a meaningful amount. Its companion is strange. An ordinary star of 0.1 suns has a radius of 0.12 suns, seven times less. Only a star that has lost most of its mass to its partner looks like that. Such pairs exist (R Canis Majoris is one), but they are rare. Two similar stars, each a little larger than a young star of the same mass, need nothing special.

So I agree with 2.070 days as the likely period. I would call it favoured, not proven.

**No dip half-way.** At 1.035 days there should be a weak second dip half-way between the main ones. ZTF gives 1.1% +/- 0.6%, and TESS gives nothing. The dim-companion model needs only about 0.6%, so this does not decide it.

## Controls

- **Shuffled cycles.** I dealt the dips at random into two sets 200 times. In 72% of these the two sets differed more than the real ones.
- **Dips at other phases.** The half-way dip search at all other phases scatters by 0.5% in ZTF.
- **Clear against clear.** Subtracting clear images from clear images leaves 9 to 11% of the eclipse signal.

## Limits

- The Gaia neighbours within 2.1 arcsec are blended with the central star in ZTF. In Gaia DR3 they add up to about 36% of its light. The true dips may be up to a third deeper. That changes the sizes in both models somewhat.
- The position in g is 2.4 sigma from the central star. Colour effects in the air can shift images by this much.
- The similar-star model holds the mass ratio between 0.7 and 1.4. The masses in suns are examples, not measurements.
- I used 1,615 of 1,850 suitable ZTF images. The others failed to download.
- I did not have the Gaia DR4 light curves for this check. The archive was down.

## Next steps

I suggest naming the central star as the source in the entry, and keeping 2.070 days as "likely".

One or two spectra will decide. Take them a quarter of the 2.070-day cycle after a dip.

| | Two similar stars, 2.070 d | Dim companion, 1.035 d |
|---|---|---|
| Lines | two sets, 200 to 280 km/s apart | one set |
| Speed of the main star | 80 to 170 km/s | 8 to 28 km/s |

At that moment the 1.035-day model has its weak eclipse and no speed at all, so the first spectrum already tells them apart. Dips fall at BJD 2458199.1063 + 1.034988 N. Good moments are 0.52 days after each dip.
