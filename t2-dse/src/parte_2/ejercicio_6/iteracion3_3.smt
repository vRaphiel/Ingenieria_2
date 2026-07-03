; iteracion3_3

;c1_0 and not c2_0 and not c1_1

(declare-fun k () Real)
(assert (< 0 3)) ; 0 < 3 (0 in range(3))
(assert (not (= (+ 5.0 k) 0)))

(assert (not (< 1 3)))

(check-sat)
