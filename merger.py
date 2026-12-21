from pypdf import PdfWriter
from pathlib import Path
import shutil
import sys


#refer to merger-autopath for notes, only differences are labeled below.
#ONLY USE THIS ONE TO REPLACE FILES IN LOCATION! BE VERY CAREFUL!!!!

def main():

    filepath = input("Copy and paste filepath here: ")

    path = Path(filepath)

    saved = ""

    array = []

    thingstoappend = []

    files = sorted(path.iterdir(), key=lambda x: (x.stem.split("-")[0], int(x.stem.split("-")[1]) if "-" in x.stem else 0))

    for pdf in files: 
        if not pdf.is_file() or pdf.suffix.lower() != ".pdf":
            continue

        array = pdf.name.split("-") 

        if "-" not in pdf.stem:
            if len(thingstoappend) > 0:
                merger = PdfWriter()
                for p in thingstoappend:
                    merger.append(p)
                merger.write(path / (saved + ".pdf"))
                thingstoappend = []
                saved = ""
                merger.close()
            #in all places where path is, it is assumed to go to the same location.
            shutil.copy2(pdf, path / pdf.name)

        elif saved == "":
            thingstoappend.append(str(pdf))
            saved = array[0]

        elif array[0] == saved:
            thingstoappend.append(str(pdf))
            saved = array[0]

        elif array[0] != saved:
            merger = PdfWriter()
            for p in thingstoappend:
                merger.append(p)
            merger.write(path / (saved + ".pdf"))
            saved = array[0]
            thingstoappend = []
            thingstoappend.append(str(pdf))
            merger.close()
    
    else:
        if len(thingstoappend) > 0:
            merger = PdfWriter()
            for p in thingstoappend:
                merger.append(p)
            merger.write(path / (saved + ".pdf"))
            saved = ""
            thingstoappend = []
            merger.close()
        else:
            print("All files moved.")
    print("All files moved.")

    
if __name__ == "__main__":
    main()