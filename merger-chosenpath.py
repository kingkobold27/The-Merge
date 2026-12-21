from pypdf import PdfWriter
from pathlib import Path
import shutil
import sys


def main():

    filepath = input("Copy and paste input filepath here: ")

    path = Path(filepath)

    destinationpath = input("Copy and past file destination path: ")

    saved = ""

    array = []

    thingstoappend = []

    for pdf in sorted(path.iterdir()): 

        array = pdf.name.split("-") 

        if "-" not in pdf.stem:
            shutil.copy2(path / pdf, destinationpath / pdf)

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
            merger.write(destinationpath / (saved + ".pdf"))
            saved = array[0]
            thingstoappend = []
            thingstoappend.append(str(pdf))
            merger.close()

    else:
        if len(thingstoappend) == 0:
            sys.exit("Nothing to Merge.")

        merger = PdfWriter()            
        for p in thingstoappend:
            merger.append(p)
        merger.write(destinationpath / (saved + ".pdf"))
        saved = array[0]
        thingstoappend = []
        merger.close()


    
if __name__ == "__main__":
    main()