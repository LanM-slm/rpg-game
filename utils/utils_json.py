import os
import json

def open_lvl():
    try:
        with open('utils/data/levels.json', 'r', encoding='utf-8') as f:
            reader = json.load(f)
            return reader
    except FileNotFoundError:
        if not os.path.exists('levels.json'):
            with open('utils/data/levels.json', 'w', encoding='utf-8') as f:
                return []    

def write_lvl(file):
    try:
        with open('utils/data/levels.json', 'w', encoding='utf-8') as f:
            json.dump(file, f)
    except FileNotFoundError:
        print('File of levels is not defined!')
        exit()   