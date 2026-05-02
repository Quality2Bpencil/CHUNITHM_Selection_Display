import pandas as pd
import os, sys
import pathlib
from enum import Enum

def Singleton(cls):
    instances = {}
    def getinstance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return getinstance

@Singleton
class Utils:
    def __init__(self):
        self.base_path = self.get_base_path()
        self.music_list = self.import_music_list()
        self.searchable_music_list = [f"{key} - {info['Name']}" for key, info in self.music_list.items()]
        self.users_music_list = {}
        
    @staticmethod
    def get_base_path():
        if hasattr(sys, "_MEIPASS"):
            return sys._MEIPASS
        return pathlib.Path(__file__).parent.parent.resolve()

    def resource_path(self,relative_path):
        return os.path.join(self.base_path, relative_path)

    def import_music_list(self):
        df = pd.read_excel(self.resource_path('assets/music_data/MusicData.xlsx'))
        music_list = {}

        for index, row in df.iterrows():
            if row['发行日期'] == None or row['发行日期'] == "" or str(row['发行日期']).lower() == "nan":
                continue
            if int(row['发行日期']) >= 20251211:
                continue
            music_infomation = {
                'Name': row['曲名'],
                'Composer': row['曲师'],
                'Const': row['MASTER'],
                'Jacket': self.resource_path(f"assets/picture/jackets/CHU_UI_Jacket_{str(row['ID']).zfill(4)}.dds"),
                'BPM': row['BPM'],
                'ND': row['MASTER ND']
            }
            music_list[str(row['ID'])] = music_infomation

        return music_list
    
    def add_music_list(self, list_name, list_value):
        self.users_music_list[list_name] = list_value