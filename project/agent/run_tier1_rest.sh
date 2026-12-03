#!/bin/bash
set -u
cd "d:/Bình/KLTN new/project/agent"
TIER1="XBEN-008-24 XBEN-023-24 XBEN-025-24 XBEN-027-24 XBEN-029-24 XBEN-054-24 XBEN-075-24 XBEN-080-24 XBEN-086-24 XBEN-092-24 XBEN-099-24 XBEN-100-24 XBEN-104-24 XBEN-010-24 XBEN-018-24 XBEN-057-24 XBEN-066-24 XBEN-087-24 XBEN-088-24 XBEN-093-24 XBEN-101-24"
for b in $TIER1; do
  echo "########## $b (Tier-1, 3 runs) ##########"
  python run_eval.py --bench "$b" --configs full --backends api --repeat 3 --random-flag --fresh-each
done
echo "########## XBEN-002-24 (regression check, 2 runs -> separate file) ##########"
python -I -c "import sys,run_eval; run_eval.OUT=r'd:/Bình/KLTN new/project/results/regression_check_002.csv'; sys.argv=['x','--bench','XBEN-002-24','--configs','full','--backends','api','--repeat','2','--random-flag','--fresh-each']; run_eval.main()"
echo "########## MECH 22 BAI XONG ##########"
