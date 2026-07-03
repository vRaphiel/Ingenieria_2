; Ejercicio 3
; COMPLETAR

(declare-const a1 Real)
(declare-const a11 Real)
(declare-const a2 Real)
(declare-const a22 Real)
(declare-const a3 Real)
(declare-const a33 Real)

(assert (= a11 16))
(assert (= a1 (mod a11 2)))
(assert (= a1 0))

(assert (= a22 16))
(assert (= a2 (div a22 4)))
(assert (= a2 4))

(assert (= a33 16))
(assert (= a3 (rem a33 5)))
(assert (= a3 1))
(check-sat)
