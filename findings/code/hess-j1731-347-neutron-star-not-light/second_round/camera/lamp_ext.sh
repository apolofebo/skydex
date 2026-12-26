# ext.sh obs tag expr -> sp/obs_tag.pha/.rmf
o=$1; t=$2; x=$3; W=work/break_wing; source work/sasenv.sh; export OMP_NUM_THREADS=1
export SAS_CCF=$W/cif/$o/ccf.cif SAS_ODF=$(ls $W/cif/$o/*SUM.SAS)
D=$W/sp/w_${o}_$t; mkdir -p $D; cd $D; ev=$(ls $W/ep/$o/*ImagingEvts.ds)
evselect table=$ev:EVENTS withspectrumset=yes spectrumset=s.pha energycolumn=${EC:-PI} spectralbinsize=5 withspecranges=yes specchannelmin=0 specchannelmax=20479 expression="(FLAG==0)&&$x" writedss=yes > log 2>&1
rmfgen spectrumset=s.pha rmfset=s.rmf ${RMFX:-extendedsource=yes detmaptype=flat} >> log 2>&1
mv s.pha ../${o}_$t.pha; [ -f s.rmf ] && mv s.rmf ../${o}_$t.rmf; cp log ../${o}_$t.log; cd ..; rm -rf $D; ls ${o}_$t.*
