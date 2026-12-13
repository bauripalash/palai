using Pkg
Pkg.activate(joinpath(@__DIR__, "..")) # Activates the MyProject environment

using Frops

val = FropsEq()    

println(val)
println("Hello") 
