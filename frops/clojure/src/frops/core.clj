(ns frops.core (:gen-class))


(require '[clojure.math :as math])

(def default-input-len 1000)
(def default-test-len 1000)
(def default-epoch 1000)
(def default-learn-rate 0.0001)
(def default-input-max 99)
(def default-test-max 99)

(defn random-input-add-entry [mx]
  (let [x (rand-int mx)
        y (rand-int mx)
        z (+ x y)]
    [x y z]))

(defn random-test-add-entry [mx]
  (let [x (rand-int mx)
        y (rand-int mx)]
    [x y]))

(defprotocol FropsTraining
  ; Generate initial weights for the model
  (gen-random-weight [this])

  ; Fillup the inputs dataset with N numbers, N = input-len
  (gen-inputs! [this])

  ; Fillup the tests dataset with N numbers, N = test-len
  (gen-tests! [this])

  ; Given two operands, predict the value of x [op] y = ?
  (predict [this x y])

  ; Train the model with single input data
  (train-single [this a b c])

  ; Start training
  (train! [this])
  ; Start prediction
  (prediction! [this]))

(defrecord Frops [input-len test-len epoch learn-rate input-max test-max weights inputs tests]
  FropsTraining
  (gen-random-weight [this]
    (reset! (:weights this) {:w1 (rand)
                             :w2 (rand)
                             :b (rand)}))
  (gen-inputs! [this]
    (reset! (:inputs this) 
            (vec (repeatedly input-len #(random-input-add-entry input-max)))))

  (gen-tests! [this]
    (reset! (:tests this) 
            (vec (repeatedly test-len #(random-test-add-entry test-max))))
    )

  (predict [this x y]
    (+ (* (:w1 @weights) x) (* (:w2 @weights) y) (:b @weights)))

  (train-single [this a b c]
    (let [predicted (predict this a b)
          loss (math/pow (- predicted c) 2)
          gw1 (* 2 (- predicted c) a)
          gw2 (* 2 (- predicted c) b)
          gb (* 2 (- predicted c))]

      (swap! weights assoc :w1 (- (:w1 @weights) (* learn-rate gw1)))
      (swap! weights assoc :w2 (- (:w2 @weights) (* learn-rate gw2)))
      (swap! weights assoc :b (- (:b @weights) (* learn-rate gb)))

      loss))
  (train! [this]
    ; List of losses per epoch
    (let [losses
          (for [e (range epoch)] ; for losses loop through epoch
            (let [loss
                  (reduce (fn [acc [a b c]]
                            ;loop through each item training and add the losses
                            (+ acc (train-single this a b c)))
                          0.0 ; `acc` accumulator start -> 0
                          @inputs) ; loop through each items in input

                  avg-loss (/ loss input-len) ;average loss in each epoch
                  ]

              (print "\rEpoch: " (inc e) " | Loss: " avg-loss)
              (flush)
              avg-loss))]

      (println)
      (last losses)))
  (prediction! [this]
    (let [errors (for [[a b] @tests] (let [predicted (predict this a b)
                                           correct (+ a b)
                                           abs-error (abs (- predicted correct))]
                                       (println a " + " b " = " predicted " | " correct " | " abs-error)
                                       abs-error))
          max-errors (apply max errors)
          mae (/ (reduce + errors) (count errors))]
      (println "Max Error: " max-errors)
      (println "MAE: " mae))))

(defn new-frops [& {:keys [input-len test-len epoch learn-rate input-max test-max]
                    :or {input-len default-input-len
                         test-len default-test-len
                         epoch default-epoch
                         learn-rate default-learn-rate
                         input-max default-input-max
                         test-max default-test-max}}]
  (->Frops input-len test-len epoch learn-rate input-max test-max (atom {:w1 0.0 :w2 0.0 :b 0.0}) (atom []) (atom [])))

(defn -main [& args]
  (let [f (new-frops)]
    (gen-random-weight f)
    (gen-inputs! f)
    (gen-tests! f)
    (println (train! f))
    (prediction! f)
    (println @(:weights f))))
