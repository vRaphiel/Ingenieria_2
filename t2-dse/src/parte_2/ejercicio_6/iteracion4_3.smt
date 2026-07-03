; iteracion4_3

(declare-fun k () Real)
(assert (< 0 3)) ; 0 < 3 (0 in range(3))
(assert (= (+ 5.0 k) 0))

(assert (< 1 3)) ; 1 < 3 (1 in range(3))
(assert (= (+ 1.0 k) 0))

(check-sat)