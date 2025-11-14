import pickle
my_dict = {'name': 'John', 'age': 30,
'city': 'New York'}
with open('dict.pkl', 'wb') as file:
    pickle.dump(my_dict, file)
with open('dict.pkl', 'rb') as file:
    loaded_dict = pickle.load(file)
print("Loaded Dictionary:", loaded_dict)