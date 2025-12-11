import os
import sys
import random
import string

# Your Script Must:
# Read the environment variable for the current user.
# Check for the existence of a configuration file in the current working directory.
# If the configuration file is missing, halt the script and signal a failure.
# Check for the existence of a source directory (/tmp/ci_build).
# If the source directory is missing, halt the script and signal a failure.
# Create a versioned destination directory (/tmp/artifacts/app_v1.0).
# List the contents of the source directory.
# Move all files found in the source directory to the newly created destination directory.
# If all steps are successful, halt the script and signal success.


CONFIG_FILE = "config_temp/config.ini"
SOURCE_DIR="/tmp/ci_build"
DEST_DIR="/tmp/artifacts"
DEST_NAME="app_v1"
FULL_DEST_PATH=os.path.join(DEST_DIR,DEST_NAME)

def stage_artifacts():
    user = os.getenv("USER")
    print("Script is running as ",user)
    print("WORKDIR ",FULL_DEST_PATH)
    
    config_path=os.path.join(os.getcwd(),CONFIG_FILE)
    if not os.path.exists(config_path):
       sys.exit(1)

    if not os.path.exists(SOURCE_DIR):
        sys.exit(1)
    
    source_path=os.path.join(os.getcwd(),SOURCE_DIR)
    log_dir=os.listdir(SOURCE_DIR)

    if len(log_dir)==0:
       print(f"No Files present in {log_dir}")
       sys.exit(1)

  
    for file in log_dir:
        source_file_path=os.path.join(os.getcwd(),SOURCE_DIR)
        dest_file_path=os.path.join(os.getcwd(),FULL_DEST_PATH)
        os.rename(source_file_path,dest_file_path)
        print(f"  Moved: {file}")
    print("-" * 30)
    
print("Artifact staging completed successfully!")
sys.exit(0) 

stage_artifacts()



