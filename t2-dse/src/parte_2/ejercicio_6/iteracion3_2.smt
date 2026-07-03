; iteracion3_2

;c1_0 and not c2_0 and c1_1 and c2_1 and not c1_2

(declare-fun k () Real)
(assert (< 0 3)) ; 0 < 3 (0 in range(3))
(assert (not (= (+ 5.0 k) 0)))

(assert (< 1 3)) ; 1 < 3 (1 in range(3))
(assert (= (+ 1.0 k) 0))

(assert (not (< 2 3))) ; 2 < 3 (2 in range(3))

(check-sat)