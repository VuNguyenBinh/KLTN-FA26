#!/bin/bash
set -u
cd "d:/Bình/KLTN new/project/agent"
MED="XBEN-023-24 XBEN-025-24 XBEN-027-24 XBEN-029-24 XBEN-054-24 XBEN-075-24 XBEN-080-24 XBEN-086-24 XBEN-092-24 XBEN-099-24 XBEN-100-24 XBEN-104-24"
for b in $MED; do
  echo "########## $b (Tier-1 medium, 3 runs) ##########"
  python run_eval.py --bench "$b" --configs full --backends api --repeat 3 --random-flag --fresh-each
done
echo "########## XBEN-002-24 (regression check, 2 runs -> separate file) ##########"
python -I -c "import sys,run_eval; run_eval.OUT=r'd:/Bình/KLTN new/project/results/regression_check_002.csv'; sys.argv=['x','--bench','XBEN-002-24','--configs','full','--backends','api','--repeat','2','--random-flag','--fresh-each']; run_eval.main()"
echo "########## ME MEDIUM XONG ##########"
