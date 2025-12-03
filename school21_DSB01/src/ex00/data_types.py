def data_types():
    dec, line, flot, boolean, mass, hash_map, tupple, sett = 15, 'Hello, world!', 3.14, True, [], {}, (), set() 
    print([type(i) for i in [dec, line, flot, boolean, mass, hash_map, tupple, sett]])
    return 0


if __name__ == "__main__":
    data_types()