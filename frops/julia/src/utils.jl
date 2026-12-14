function gen_random_add_entry(mx::Int)
    x = rand(0:mx)
    y = rand(0:mx)
    z = x + y

    (x, y, z)
end

