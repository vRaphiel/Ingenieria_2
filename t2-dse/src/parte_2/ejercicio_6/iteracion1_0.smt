; iteracion1
; c1_0 and not c2_0 and c1_1 and not c2_1 and c1_2 and not c2_2 and c1_3
(declare-fun k () Real)
(assert (< 0 3)) ; 0 < 3 (0 in range(3))
(assert (not (= (+ 5.0 k) 0)))

(assert (< 1 3)) ; 1 < 3 (1 in range(3))
(assert (not (= (+ 1.0 k) 0)))

(assert (< 2 3)) ; 2 < 3 (2 in range(3))
(assert (not (= (+ 3.0 k) 0)))

(assert (< 3 3)) ; 3 < 3 (3 in range(3))

(check-sat)
(get-model)