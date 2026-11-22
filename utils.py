import pickle

def load_data(filename):
    with open(filename, 'rb') as file:
        data = pickle.load(file)
    return data


def save_data(filename:str, data:list):
    with open(filename, 'wb') as file:
        pickle.dump(data, file)
