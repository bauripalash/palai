(ns frops.core)

(def default-input-len 1000)
(def default-test-len 1000)
(def default-epoch 1000)
(def default-learn-rate 0.0001)
(def default-input-max 99)
(def default-test-max 99)

(def weights (atom {:w1 0.0
                    :w2 0.0
                    :b 0.0}))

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
  (gen-random-weight [this]))

(defrecord Frops [input-len test-len epoch learn-rate input-max test-max]
  FropsTraining
  (gen-random-weight [this]
    (swap! weights assoc :w1 (rand))
    (swap! weights assoc :w2 (rand))
    (swap! weights assoc :b (rand))))

(defn new-frops [& {:keys [input-len test-len epoch learn-rate input-max test-max]
                    :or {input-len default-input-len
                         test-len default-test-len
                         epoch default-epoch
                         learn-rate default-learn-rate
                         input-max default-input-max
                         test-max default-test-max}}]
  (->Frops input-len test-len epoch learn-rate input-max test-max))

(defn -main [& args]
  (println (random-input-add-entry 100))
  (println (random-test-add-entry 100))
  (def f (new-frops))
  (gen-random-weight f)
  (println weights))
