import gleam/float
import gleam/int
import gleam/string
import gleam/io
import fropseq


pub type Frops{
  Frops(input_max : Int, test_max : Int)
}

fn gen_random_add_entry(mx : Int) -> List(Int){
  let a = int.random(mx)
  let b = int.random(mx)
  let c = a + b

  [a, b, c]
}

pub fn main() -> Nil {
  io.println(string.inspect(fropseq.new()))
}
