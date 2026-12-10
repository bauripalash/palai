import gleam/int
import gleam/float

pub type FropEq{
  FropsEq(w1 : Float, w2 : Float, b : Float)
}

pub fn new() -> FropEq{
  FropsEq(float.random(), float.random(), float.random())
}

pub fn predict(eq : FropEq, a : Int, b : Int) -> Float{
  let result : Float = eq.w1 *. int.to_float(a) +. eq.w2 *. int.to_float(b) +. eq.b
  result
}
