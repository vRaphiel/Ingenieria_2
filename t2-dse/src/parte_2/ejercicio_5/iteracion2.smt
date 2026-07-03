; iteracion2
(declare-const a Int)
(declare-const b Int)
(declare-const c Int)
(assert (not (or (<= a 0) (<= b 0) (<= c 0))))
(assert (and (> (+ a b) c) (and (> (+ a c) b) (> (+ b c) a))))
(assert (not (and (= a b) (= b c))))
(check-sat)
(get-model)