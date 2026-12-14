struct FropsModel 
    inputs::Vector{NTuple{3, Int}}
    tests::Vector{NTuple{3, Int}}
    eq::FropsEq
    conf::FropsConfig

    function FropsModel(conf::FropsConfig)
        conf = conf
        eq = FropsEq()
        inputs = []
        tests = []
        new(inputs, tests, eq, conf)
    end
end

function model_print_weights(m::FropsModel)
    println("[w1:$(m.eq.w1), w2:$(m.eq.w2), b:$(m.eq.b)]")
end

function model_gen_inputs(m::FropsModel)
    for _ in 0:m.conf.input_len
        push!(m.inputs, gen_random_add_entry(m.conf.input_max))
    end 
end

function model_gen_tests(m::FropsModel)
    for _ in 0:m.conf.test_len
        push!(m.tests, gen_random_add_entry(m.conf.test_max))
    end
end

function model_train_single(m::FropsModel, a::Int, b::Int, c::Int)
    predicted = eq_predict(m.eq, a, b)
    loss = (predicted - c) ^ 2

    gw1 = 2 * (predicted - c) * a
    gw2 = 2 * (predicted - c) * b
    gb = 2 * (predicted - c)

    m.eq.w1 -= m.conf.learn_rate * gw1
    m.eq.w2 -= m.conf.learn_rate * gw2
    m.eq.b -= m.conf.learn_rate * gb

    loss
end

function model_train_epoch(m::FropsModel)
    loss::Float64 = 0

    for (a,b,c) in m.inputs
        loss += model_train_single(m, a, b, c)
    end

    loss / m.conf.input_len
end

function model_train(m::FropsModel)
    for i in 0:m.conf.epoch
        avgloss = model_train_epoch(m)
        print("\rE{$i}: Average loss: $avgloss")
    end
    println("")
end

function model_prediction(m::FropsModel)
    errors::Vector{Float64} = []

    for (a,b,c) in m.tests
        predicted = eq_predict(m.eq, a, b)
        correct = c
        #println("$(a) + $(b) = $(predicted) | $(correct)")
        abs_error = abs(predicted - correct)
        push!(errors, abs_error)
    end

    max_error = maximum(errors)
    mae = sum(errors) / length(errors)

    println("\t==== Evaluation ====")
    println("\tTest samples : $(m.conf.test_len)")
    println("\tMax error : $(max_error)")
    println("\tMAE : $(mae)")
    println("\t====================")
    println("\t====================")
    
end
