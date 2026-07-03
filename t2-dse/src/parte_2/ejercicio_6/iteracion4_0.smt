; iteracion4_0

(declare-fun k () Real)
(assert (< 0 3)) ; 0 < 3 (0 in range(3))
(assert (= (+ 5.0 k) 0))

(assert (< 1 3)) ; 1 < 3 (1 in range(3))
(assert (not (= (+ 1.0 k) 0)))

(assert (< 2 3)) ; 2 < 3 (2 in range(3))
(assert (not (= (+ 3.0 k) 0)))

(assert (< 3 3)) ; 3 < 3 (3 in range(3))

(check-sat)