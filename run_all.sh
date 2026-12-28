#!/bin/sh
# Runs the three finite checks. Usage: sh run_all.sh [python]
PY=${1:-python3}
cd "$(dirname "$0")" || exit 1
mkdir -p logs
st=0
for f in check1 check2 check3; do
  "$PY" -c 'import runpy, signal, sys
signal.alarm(300)
sys.argv = [sys.argv[1]]
runpy.run_path(sys.argv[0], run_name="__main__")' "code/$f.py" > "logs/$f.log" 2>&1
  rc=$?
  cat "logs/$f.log"
  if [ $rc -ne 0 ] || ! grep -q "^$f OK\$" "logs/$f.log"; then
    echo "$f FAILED (exit $rc)"
    st=1
  fi
done
[ $st -eq 0 ] && echo "ALL OK"
exit $st
