using Pkg
Pkg.activate(joinpath(@__DIR__, ".."))

using Frops

function (@main)(args)
    conf = FropsConfig()
    println(args)
    if length(args) == 1
        conf.input_len = parse(Int, args[1])
    end

    if length(args) == 2
        conf.input_len = parse(Int, args[1])
        conf.epoch = parse(Int, args[2])
    end
    println(conf.input_len, ",", conf.epoch)
    model = FropsModel(conf)
    model_gen_inputs(model)
    model_gen_tests(model)
    model_train(model)
    #println(model.inputs)
    model_prediction(model)
    model_print_weights(model)   
end


