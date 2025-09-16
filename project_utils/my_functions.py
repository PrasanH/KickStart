import os
import subprocess
import webbrowser


def open_files(file_list):
    for file in file_list:
        os.startfile(file)


def open_folders(folder_list):
    for folder in folder_list:
        os.startfile(folder)


def open_websites(urls):
    for url in urls:
        webbrowser.open_new_tab(url)



