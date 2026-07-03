; iteracion3_3

;c1_0 and c2_0

(declare-fun k () Real)
(assert (< 0 3)) ; 0 < 3 (0 in range(3))
(assert (= (+ 5.0 k) 0))

(check-sat)
(get-model)
