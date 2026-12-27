import os
import pickle
import logging

logging.basicConfig(filename="metro.log", level=logging.INFO ,format='%(asctime)s %(levelname)s: %(message)s')

logger = logging.getLogger()
USERS_FILE =  "users.pk"
CARDS_FILE = "cards.pk"
TRAVEL_FILE = "travel.pk"

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def load_data(filename):
    if not os.path.exists(filename):
        return []
    try:
        with open(filename, 'rb') as file:
            data = pickle.load(file)
        return data
    except Exception as e:
        logger.error(f"Failed to load file: {e}")
        raise


def save_data(filename:str, data:list):
    try:
        with open(filename, 'wb') as file:
            pickle.dump(data, file)
            logger.info(f"Data saved successfully to {filename}.")
    except Exception as e:
        logger.error(f"Failed to save file: {e}")
        raise



