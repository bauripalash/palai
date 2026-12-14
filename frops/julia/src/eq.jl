mutable struct FropsEq
    w1::Float64
    w2::Float64
    b::Float64

    function FropsEq()
        new(rand(), rand(), rand()) 
    end


end

function eq_predict(eq::FropsEq, x::Int, y::Int)::Float64
    eq.w1 * x + eq.w2 * y + eq.b
end

function eq_update!(eq::FropsEq, w1::Float64, w2::Float64, b::Float64)
    eq.w1 = w1
    eq.w2 = w2
    eq.b = b
end
