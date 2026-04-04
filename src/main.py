import shutil
import os
import sys

from copystatic import copy_files_recursive
from gencontent import generate_pages_recursive 

dir_path_static = "./static"
dir_path_public = "./docs" #changed to docs for github pages
dir_path_content = "./content"
template_path = "./template.html"


def main():
    print("Deleting public directory...")
    if os.path.exists(dir_path_public):
        shutil.rmtree(dir_path_public)

    print("Copying static files to public directory...")
    copy_files_recursive(dir_path_static, dir_path_public)
   
    # get basepath from CLI arg or default to '/'
    basepath = sys.argv[1] if len(sys.argv) > 1 else '/'
    print(f"Using basepath: {basepath}")
  
    print("Generating pages...")
    generate_pages_recursive(dir_path_content, template_path, dir_path_public, basepath)

if __name__ == "__main__":
	main()


