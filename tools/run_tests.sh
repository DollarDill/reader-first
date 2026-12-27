#!/bin/sh
# Run every test of this repository, six files at once, and each slow file one test at a time.
# Usage, from the root: sh tools/run_tests.sh   Exits 1 when a test fails, or when a listed test did not run.
T=$(mktemp -d); trap 'rm -r "${T:?}"' EXIT; SLOW="evals/harness/container/test_container.py .claude/skills/release/scripts/test_public_copy.py"
cat > $T/one.sh <<'X'
f=${2%%::*}; c=${2#*::}; n=$(echo "$2" | tr '/:' __); cd $(dirname $f)
if [ "$c" = "$2" ]; then uv run -q --no-project --with pyyaml python -m unittest discover -p $(basename $f) >$1/$n.log 2>&1
else python3 -m unittest $(basename $f .py).$c >$1/$n.log 2>&1; fi
echo "$? $2 $(grep -h ^Ran $1/$n.log)" >>$1/sum
X
{ for s in $SLOW; do [ ! -f $s ] || (cd $(dirname $s) && python3 -c "
import unittest, $(basename $s .py) as t
for n, c in vars(t).items():
    if isinstance(c, type) and issubclass(c, unittest.TestCase) and unittest.defaultTestLoader.getTestCaseNames(c):
        for m in unittest.defaultTestLoader.getTestCaseNames(c): print('$s::' + n + '.' + m)" || echo $s); done
  git ls-files --cached --others --exclude-standard '*test_*.py' | grep -vE '/files/|^eval-workspaces|^research|^tools|test_container.py$|test_public_copy.py$' | sort -u; } > $T/list
xargs -P6 -n1 sh $T/one.sh $T < $T/list
echo "listed $(wc -l <$T/list) ran $(wc -l <$T/sum)"; awk '{n+=$4; if($1)b++}END{print n" tests, failing: "b+0}' $T/sum
for f in $(grep -v '^0 ' $T/sum | awk '{print $2}'); do echo "== $f"; grep -E '^(FAIL|ERROR|[A-Za-z]*Error)' $T/$(echo $f | tr '/:' __).log | cut -c1-220 | head -8; done
for l in $T/*.log; do echo "$(grep ^Ran $l | awk '{print $5}') $(basename $l)"; done | sort -rn | head -3
[ "$(wc -l <$T/list)" -gt 0 ] && [ "$(wc -l <$T/list)" -eq "$(wc -l <$T/sum)" ] && ! grep -qv "^0 " $T/sum
