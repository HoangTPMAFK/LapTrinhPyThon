import pickle
my_tuple = (10, 20, 30, 'Hello')
with open('tuple.pkl', 'wb') as file:
    pickle.dump(my_tuple, file)
with open('tuple.pkl', 'rb') as file:
    loaded_tuple = pickle.load(file)
print("Loaded Tuple:", loaded_tuple)