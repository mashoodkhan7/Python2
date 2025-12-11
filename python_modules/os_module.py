import os

#Get current dir where python file is running
print("Current working dir ",os.getcwd)

#Reads environment variable values
env=os.environ.get("GITHUB_REPOSITORY")
print("Repo user name ",env)

#check if path exists 
path="/workspaces/Python2/python_modules"
new_folder="learning_python"

if os.path.exists(path):
    print("Path is present ",path)
else:
    print("Path is not present ",path)

#creates new dir
#os.mkdir("test")


#join two folders  
try:
    if os.path.exists(path):
     full_path=os.path.join(path,new_folder)
     os.mkdir(full_path)
except:
    print("Folder Already exists")

#list all files from dir
print(os.listdir(path))

#renames the files 
src="/workspaces/Python2/python_modules/os.py"
dest="/workspaces/Python2/python_modules/os_module.py"
os.rename(src,dest)



