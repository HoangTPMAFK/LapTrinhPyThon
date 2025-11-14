import pickle
list_data = [1, 2, 3]
dict_data = {'a': 1, 'b': 2}
string_data = "Hello, World!"
with open('multiple.pkl', 'wb') as file:
    pickle.dump(list_data, file)
    pickle.dump(dict_data, file)
    pickle.dump(string_data, file)
with open('multiple.pkl', 'rb') as file:
    loaded_list = pickle.load(file)
    loaded_dict = pickle.load(file)
    loaded_string = pickle.load(file)
print("Loaded List:", loaded_list)
print("Loaded Dictionary:", loaded_dict)
print("Loaded String:", loaded_string)