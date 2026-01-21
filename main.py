import os
import shutil

#Folder Path You Want To Organize
FOLDER_PATH=os.getcwd() #Current Working Directory

#File Type Mapping
FILE_TYPES={
    'Images':['.jpg','.png','.jpeg','.gif','.bmp','.tiff'],
    'Documents':['.pdf','.docx','.doc','.txt','.xlsx','.pptx'],
    'Audio':['.mp3','.wav','.aac','.flac'],
    'Videos':['.mp4','.avi','.mov','.mkv'],
    'Archieves':['.zip','.rar','.tar','.gz'],
    'Scripts':['.css','.html','.js','.sh','.bat'],
}

#Create Folder If Not Exists
for folder in FILE_TYPES.keys():    #Create Folder For Each File Types
    folder_path=os.path.join(FOLDER_PATH,folder)
    if not os.path.exists(folder_path):   #check if folder is not exists 
        os.makedirs(folder_path)          #create Folder
        
#organize Files
for file in os.listdir(FOLDER_PATH):
    file_path=os.path.join(FOLDER_PATH,file)
    
    #Skip Folders
    if os.path.isdir(file_path):
        continue
    #Get File Extension
    # print(os.path.splitext(file))
    file_ext=os.path.splitext(file)[1].lower()
    
    for folder, extension in FILE_TYPES.items():
        if file_ext in extension:
            shutil.move(file_path,os.path.join(FOLDER_PATH,folder,file))
            
print("Files Organized Sucessfully✅")
    