# THE MERGE
Made this for work because we didn't like how tedious it was to merge PDFs. This should speed up the process significantly.

*Intended for Windows*

#### Rules
This merges based on "-" in your files so make sure your files follow a convention that will not break on the "-" except on then end. Not to mention that the files need to be named the same thing up until you "-". This is how the code identifies the files as needed to be merged. 
e.g: file_file_##-1, file_file_##-2 will merge

*If used, generally use the merger-chosenpath.py or merger.py*

OK have fun :)

## This needs pypdf to work (make sure pip is up to date)
  - python.exe -m pip install --upgrade pip
  - pip install pypdf 
    
## merger
This is the default use, it will use the path you paste as the path to merge pdfs. Use this if you are comfortable with overwriting your files.

## merger-chosenpath
Probably the best version. Use this. It has a source and destination path to be pasted. Once pasted, it'll move your stuff.
It will make a directory if it didn't exist before.

## merger-autopath
This version is intended for my usage. Generally don't use this outside of using my comments. 
