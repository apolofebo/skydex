"""Fetch both light curves of every star in stars.csv, and those of TIC 158631654 (about 1 GB)."""
import os
from concurrent.futures import ThreadPoolExecutor
from qget import fetch
os.makedirs('qlp',exist_ok=True)
J=[(int(l.split(',')[1]),int(l.split(',')[0]),p) for l in open('stars.csv') for p in('QLP','SPOC')]+[(158631654,s,p) for s in(14,40,41,53,54,74,75,80,81,82) for p in('QLP','SPOC')]
with ThreadPoolExecutor(4) as ex:list(ex.map(lambda a:fetch(*a),J))
