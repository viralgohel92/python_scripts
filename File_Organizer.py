import os 
import shutil

def file_organizer(folder):

    for items in os.listdir(folder):
       paths = os.path.join(folder , items) # join the path 
       name , ext = os.path.splitext(paths) #split the path until last dot 

       folder_create = ext[1:]
       target_folder = os.path.join(folder,folder_create)
       if(os.path.isdir(target_folder)):
            shutil.move(paths,target_folder)
        
       else:
           os.makedirs(target_folder)
           shutil.move(paths,target_folder)
           
            
folder_name = input("enter a folder name for file organize : ")
file_organizer(folder_name)
