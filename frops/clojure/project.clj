(defproject frops "0.1.0-SNAPSHOT"
  :description "Palash Bauri's AI Experiment Collection : frops"
  :url "http://github.com/bauripalash/palai"
  :license {:name "MIT"
            :url ""}
  :dependencies [[org.clojure/clojure "1.11.1"]]
  :main ^:skip-aot frops.core
  :target-path "target/%s"
  :profiles {:uberjar {:aot :all
                       :jvm-opts ["-Dclojure.compiler.direct-linking=true"]}})
