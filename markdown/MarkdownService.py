# %%
from datetime import datetime
import os


def timestamp_gen():
    today = datetime.today()
    ymd_n_hour = f"{today}".split(' ')
    ymd, hour = ymd_n_hour[0], ymd_n_hour[1].split('.')[0].replace(':', '-')
    timestamp = f"{ymd}_"
    return timestamp

timestamp = timestamp_gen()

print(timestamp)


class Writer():

    def writer(file_name=f"file_{timestamp}.txt", file_path="."):
        
        final_file_definition = os.path.join(file_path, file_name)
        with open() as file:
            ...


class MarkdownGenerator(str):
    
    def __init__(self):
        ...

    def title():
        ...
