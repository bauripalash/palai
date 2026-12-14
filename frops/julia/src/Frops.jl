module Frops


include("eq.jl")
include("fconf.jl")
include("model.jl")
include("utils.jl")

export FropsEq 
export FropsConfig
export FropsModel

export model_gen_inputs
export model_gen_tests
export model_print_weights
export model_train
export model_prediction

end # module frops


    
