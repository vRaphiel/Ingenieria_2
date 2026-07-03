; iteracion1
(declare-fun n () Int)
(assert (< 0 n))
(check-sat)
(get-model)