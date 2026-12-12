#lang racket

(require data/gvector)

(define default-learn-rate 0.0001)

(define (gen-random-input-entry [mx 99])
  (define x (random (+ mx 1)))
  (define y (random (+ mx 1)))
  (define z (+ x y))
  (list x y z))

(define (gen-random-test-entry [mx 99])
  (define x (random (+ mx 1)))
  (define y (random (+ mx 1)))
  (define z (+ x y))
  (list x y z))

(define (gvector-max gv)
  (for/fold ([cur-max (gvector-ref gv 0)]) ([x (in-gvector gv)])
    (max cur-max x)))
(define (gvector-sum gv)
  (for/sum ([x (in-gvector gv)]) x))

(define FropsEq%
  (class object%
    (init-field [w1 0.0] [w2 0.0] [b 0.0])

    (super-new)
    (define/public (initw)
      (set! w1 (random))
      (set! w2 (random))
      (set! b (random)))

    (define/public (update gw1 gw2 gb lr)
      (set! w1 (- w1 (* lr gw1)))
      (set! w2 (- w2 (* lr gw2)))
      (set! b (- b (* lr gb))))

    (define/public (p x y) (+ (* w1 x) (* w2 y) b))

    (define/public (get-weights) (list w1 w2 b))))

(define Frops%
  (class object%
    (init-field [input-len 1000]
                [test-len 1000]
                [epoch 1000]
                [learn-rate default-learn-rate]
                [input-max 99]
                [test-max 99])

    (field [inputs (make-gvector)])
    (field [tests (make-gvector)])
    (field [eqn (new FropsEq%)])

    (super-new)

    (define/public (init) (send eqn initw))

    (define/public (gen-inputs)
      (for ([i input-len])
        (gvector-add! inputs (gen-random-input-entry input-max))))

    (define/public (gen-tests)
      (for ([i test-len])
        (gvector-add! tests (gen-random-test-entry test-max))))

    (define/public (gen-data)
      (gen-inputs)
      (gen-tests))

    (define/public (train-single a b c)
      (define predicted (send eqn p a b))
      (define loss (expt (- predicted c) 2))
      (define gw1 (* 2 (- predicted c) a))
      (define gw2 (* 2 (- predicted c) b))
      (define gb (* 2 (- predicted c)))
      (send eqn update gw1 gw2 gb learn-rate)
      loss)

    (define/public (train-epoch)
      (for ([item (in-gvector inputs)])
        (match-define (list x y z) item)
        (train-single x y z)))

    (define/public (train)
      (for ([i epoch])
        (train-epoch)
        (printf "\rEpoch: ~a" i))
      (newline))

    (define/public (predict)
      (define errors (make-gvector))
      (for ([item (in-gvector tests)])
        (match-define (list a b c) item)
        (define predicted (send eqn p a b))
        (define correct c)
        (define abs-error (abs (- predicted correct)))
        (gvector-add! errors abs-error)

        (printf "~a + ~a = ~a | Correct: ~a | AbsError: ~a" a b predicted correct abs-error)
        (newline))
      (define max-errors (gvector-max errors))
      (define mae (/ (gvector-sum errors) (gvector-count errors)))
      (printf "==== Evolution ====")
      (newline)
      (printf "= Test Sample ~a" (gvector-count tests))
      (newline)
      (printf "= Max Errors ~a" max-errors)
      (newline)
      (printf "= MAE ~a" mae)
      (newline)
      (printf "====================")
      (newline)
      (printf "~a" (get-weights))
      (newline))

    (define/public (get-weights) (send eqn get-weights))))

(module+ main
  (define f (new Frops%))
  (send f init)
  (send f gen-data)
  (send f train)
  (send f predict))
