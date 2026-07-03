; iteracion4_4

(declare-fun k () Real)
(assert (< 0 3)) ; 0 < 3 (0 in range(3))
(assert (= (+ 5.0 k) 0))

(assert (not (< 1 3)))

(check-sat)