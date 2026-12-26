#!/bin/bash
# XMM-Newton spectra of XMMU J173203.3-344518 as used here. Made with SAS 22.1.0.
#
# Needs: SAS set up (SAS_DIR, SAS_CCFPATH with the current calibration files), HEASoft, and the public raw data (ODF) of the
# four observations from the XMM-Newton Science Archive, unpacked into odf/<obsid>/.
#
#   bash extract_xmm.sh            all four observations; spectra land in spectra/ for fit_mass.py, fit_rivals.py and fit_xspec.py
#
# 0405680201 (2007), 0694030101 (March 2013), 0722090101 (October 2013; the MOS1 chip with the star is dead), 0722190201 (2014, pn small window)
set -e
TOP=$PWD; mkdir -p spectra work

prepare() {   # obsid: calibration index, summary file, event lists
  mkdir -p "$TOP/work/$1"; cd "$TOP/work/$1"
  export SAS_ODF="$TOP/odf/$1"
  cifbuild; export SAS_CCF="$PWD/ccf.cif"
  odfingest; SAS_ODF=$(ls "$PWD"/*SUM.SAS); export SAS_ODF
  epproc; emproc
}

spectrum() {  # obsid camera flare_limit radius_arcsec source_region background_region
  local ob=$1 cam=$2 limit=$3 name=$1_$2_$4 src=$5 bkg=$6 ev keep top hard
  case $cam in
    pn)   ev=$(ls ./*EPN*ImagingEvts.ds);   keep='(FLAG==0)&&(PATTERN<=4)';     top=20479; hard='#XMMEA_EP&&(PI in [10000:12000])&&(PATTERN==0)';;
    mos1) ev=$(ls ./*EMOS1*ImagingEvts.ds); keep='#XMMEA_EM&&(PATTERN<=12)';    top=11999; hard='#XMMEA_EM&&(PI>10000)&&(PATTERN==0)';;
    mos2) ev=$(ls ./*EMOS2*ImagingEvts.ds); keep='#XMMEA_EM&&(PATTERN<=12)';    top=11999; hard='#XMMEA_EM&&(PI>10000)&&(PATTERN==0)';;
  esac
  # quiet times only: hard light of the whole camera, 100 s steps, below the limit (counts per second)
  evselect table="$ev:EVENTS" withrateset=yes rateset=${cam}_flare.lc timecolumn=TIME timebinsize=100 maketimecolumn=yes makeratecolumn=yes expression="$hard"
  tabgtigen table=${cam}_flare.lc expression="RATE<=$limit" gtiset=${name}_gti.fits
  for k in src bkg; do
    if [ $k = src ]; then region=$src; else region=$bkg; fi
    evselect table="$ev:EVENTS" withspectrumset=yes spectrumset=${name}_$k.pha energycolumn=PI spectralbinsize=5 \
      withspecranges=yes specchannelmin=0 specchannelmax=$top expression="$keep&&gti(${name}_gti.fits,TIME)&&((X,Y) IN $region)" writedss=yes
    backscale spectrumset=${name}_$k.pha badpixlocation="$ev"
  done
  rmfgen spectrumset=${name}_src.pha rmfset=$name.rmf
  arfgen spectrumset=${name}_src.pha arfset=$name.arf withrmfset=yes rmfset=$name.rmf badpixlocation="$ev" detmaptype=psf
  cp ${name}_src.pha ${name}_bkg.pha $name.rmf $name.arf "$TOP/spectra/"
}

# Regions are in sky pixels of 0.05 arcsec: 400 = 20 arcsec, 750 = 37.5, 1000 = 50, 1800 = 90, 4000 = 200.
# Background: pn a circle at the same distance from the readout, MOS a ring around the star.
both() {      # obsid camera flare_limit x y background
  spectrum $1 $2 $3 20 "circle($4,$5,400)"  "$6"
  spectrum $1 $2 $3 50 "circle($4,$5,1000)" "$6"
}

prepare 0405680201
both 0405680201 pn   0.60 30969 16769 "circle(35669,17000,1800)"
both 0405680201 mos1 0.35 30956 16765 "annulus(30956,16765,1800,4000)"
both 0405680201 mos2 0.35 30967 16768 "annulus(30967,16768,1800,4000)"

prepare 0694030101
both 0694030101 pn   0.40 15133 27221 "circle(19333,27321,1800)"
both 0694030101 mos1 0.35 15128 27227 "annulus(15128,27227,1800,4000)"
both 0694030101 mos2 0.35 15129 27224 "annulus(15129,27224,1800,4000)"

prepare 0722090101
both 0722090101 pn   0.40 31491 35780 "circle(36291,36380,1800)"
both 0722090101 mos2 0.35 31488 35776 "annulus(31488,35776,1800,4000)"

prepare 0722190201   # small window: 20 and 37.5 arcsec, background circle of 50 arcsec
spectrum 0722190201 pn 0.10 20   "circle(24774,24216,400)" "circle(25774,27516,1000)"
spectrum 0722190201 pn 0.10 37.5 "circle(24774,24216,750)" "circle(25774,27516,1000)"
