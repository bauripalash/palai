import random

INPUTS : list[list[int]] = []
INPUT_LEN : int = 1000

WEIGHTS : dict[str,float] = {
    "w1" : 0.0,
    "w2" : 0.0,
    "b"  : 0.0,
}


RATE = 0.0001

def get_random_addition(mx : int = 99) -> list[int]:
    x = random.randint(1, mx)
    y = random.randint(1, mx)
    z = x + y
    return [x,y,z]

def fill_data(n : int = INPUT_LEN):
    for i in range(n):
        INPUTS.append(get_random_addition())

def setup_weights():
    w1 = random.random()
    w2 = random.random()
    b = random.random()

    WEIGHTS["w1"] = w1
    WEIGHTS["w2"] = w2
    WEIGHTS["b"] = b

def predict(x : int, y : int) -> float:
    z = WEIGHTS["w1"] * x + WEIGHTS["w2"] * y + WEIGHTS["b"]
    return z

def train_one(x : int, y : int, z : int):
    predicted = predict(x, y)
    loss = (predicted - z) ** 2

    gw1 = 2 * (predicted - z) * x
    gw2 = 2 * (predicted - z) * y
    gb = 2 * (predicted - z)

    WEIGHTS["w1"] -= RATE * gw1
    WEIGHTS["w2"] -= RATE * gw2
    WEIGHTS["b"] -= RATE * gb

    return loss


def train():
    for i in range(INPUT_LEN):
        inp = INPUTS[i]
        _ = train_one(inp[0], inp[1], inp[2])
        

def main():
    print("==== Start Setting Up ====")
    fill_data()
    setup_weights()
    print(f"Weights : w1({WEIGHTS['w1']}), w2({WEIGHTS['w2']}), b({WEIGHTS['b']})")
    print("===== End Setting Up =====")

    print("===== Start Training =====")
    for i in range(1000):
        train()
    print(f"Weights : w1({WEIGHTS['w1']}), w2({WEIGHTS['w2']}), b({WEIGHTS['b']})")
    print("====== End Training ======")


if __name__ == "__main__":
    main()
