FROPS_DEF_INPUT_LEN = 1000
FROPS_DEF_TEST_LEN = 1000
FROPS_DEF_INPUT_MAX = 99
FROPS_DEF_TEST_MAX = 99
FROPS_DEF_EPOCH = 1000
FROPS_DEF_LEARN_RATE::Float64 = 0.0001

mutable struct FropsConfig 
    input_len::Int
    test_len::Int
    input_max::Int
    test_max::Int
    epoch::Int
    learn_rate::Float64

    function FropsConfig()
        new(FROPS_DEF_INPUT_LEN, FROPS_DEF_TEST_LEN, FROPS_DEF_INPUT_MAX, FROPS_DEF_TEST_MAX, FROPS_DEF_EPOCH, FROPS_DEF_LEARN_RATE)
    end
end
