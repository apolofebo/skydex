#!/bin/bash
# proc.sh OBSID ODFDIR RA DEC EXTRA...   full rgsproc, own folder
O=$1; W=$2; RA=$3; DEC=$4; shift 4
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
source work/sasenv.sh
export SAS_CCF=$W/ccf.cif SAS_ODF=$(ls $W/*SUM.SAS)
D=work/rgs/proc/$O; mkdir -p $D; cd $D
rgsproc orders='1 2' withsrc=yes srclabel=star srcstyle=radec srcra=$RA srcdec=$DEC withbackgroundmodel=no "$@" > rgsproc.log 2>&1
echo exit $? $(date -u) >> rgsproc.log
