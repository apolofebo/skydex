#!/bin/sh
# How the included ZTF light curves were downloaded (slow; one request at a time). Extra columns were then removed.
U=https://irsa.ipac.caltech.edu/cgi-bin/ZTF/nph_light_curves
for o in 590113400041417 591116300040208 590213400121049 591216300099451; do curl -o z_$o.csv "$U?ID=$o&FORMAT=csv&BAD_CATFLAGS_MASK=32768"; done
curl -o z_i.csv "$U?POS=CIRCLE+292.298125+21.533614+0.0004&BANDNAME=i&FORMAT=csv&BAD_CATFLAGS_MASK=32768"
