# Run log (jack, 2026-12-11 21:30Z–22:40Z)

## Fresh unpack and hashes

```
$ sha256sum -c SHA256SUMS          # in the notes package
232 files, 232/232 OK
$ sh theorem51/run_verify.sh
rows 581 vars 1905 columns 185
Farkas (unshifted) True 1.0  shifted True 0.75
  pricing x=36: ok ... x=56: ok
VERDICT CERTIFIED INFEASIBLE (r=0, L=287820)
x=36: nodes 145 ... x=56: nodes 39 ... VERDICT PRICING PROVED
rows 581 vars 1931 columns 109
Farkas (unshifted) True 1.0  shifted True 0.75
VERDICT CERTIFIED INFEASIBLE (r=0, L=309960)
x=36: nodes 1 ... x=45: nodes 95 ... x=56: nodes 7 ... VERDICT PRICING PROVED
529 rows, 338 vars / 345 vars: violations 0, 0 -> POSITIVE CONTROL PASSED
LB - UB = 3/4 (both pairs, farkas_indep)
real 1m16.366s
```

Full output: `run_verify_2120.log`.

## Independent master

```
$ python3 indep_check.py 287820 cert_dw_0_287820.json
L=287820: rows mine 581, reference 581, unknowns mine 1906, reference 1905
canonical rows only in mine: 0 | only in reference: 0
  shifted certificate, multipliers on 327 rows: LB - UB = 3/4 -> INFEASIBLE (certificate valid)
$ python3 indep_check.py 309960 cert_dw_0_309960.json
L=309960: rows mine 581, reference 581, unknowns mine 1932, reference 1931
canonical rows only in mine: 0 | only in reference: 0
  shifted certificate, multipliers on 353 rows: LB - UB = 3/4 -> INFEASIBLE (certificate valid)
```

## Theorem 5.2 (counts against two builders)

```
$ python3 eval_indep.py 26+30+36+37 3240        # and 3321, and both with "full"
A = [26,30,36,37], r = 0, |L| = 287820: ... 37974 unknowns, 35178 rows, 12 Marshall pairs
variable bounds violated: 0 [] ; rows violated: none
FEASIBLE (exact)
   (309960: 36798/34564; 295282: 38728/36103; 317422: 34338/32628)
$ python3 eval_indep.py 26+30+36 3240           # control
NOT a feasible point   (line-solid-moment and flag-lp rows violated)
$ python3 eval_theirs.py <cl8 code> . 26+30+36+37 3240
supplement system ... 38610 unknowns, 34571 rows ... FEASIBLE (exact) for the supplement system
   (309960: 37434/33957; 295282: 39364/35507; 317422: 34974/32032)
```

## Theorem 6.1 (forcing certificates, CHECK=file, no solver)

```
indep: (0,287820) 3.064249094978736e-06 | (0,309960) 4.5692636308488075e-06
       (1,295282) 0.000177271953979126  | (1,317422) 4.895331864078768e-07
negctl (no exclusion): 4172846.487272095 | 27122470.675120432 ; with only N40=0: 2155974.901325207
theirs (regenerated at the current builder): 3.74e-06, 4.67e-05, 1.93e-04, 1.16e-03
```
