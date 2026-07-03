; iteracion2
(declare-fun n () Int)
(assert (< 0 n))
(assert (< 1 n))
(assert (< 2 n))
(check-sat)
(get-model)