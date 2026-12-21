from pypdf import PdfWriter
from pathlib import Path
import shutil

#refer to merger-autopath for notes, only differences are labeled below.

def main():

    filepath = input("Copy and paste filepath source here: ")

    path = Path(filepath)

    #declare path instead of assuming. that is the only difference.
    destinationpath = input("Copy and paste filepath destination here: ")

    destinationpath.mkdir(parents=True, exist_ok=True)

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
                merger.write(destinationpath / (saved + ".pdf"))
                thingstoappend = []
                saved = ""
                merger.close()

            shutil.copy2(pdf, destinationpath / pdf.name)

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
        if len(thingstoappend) > 0:
            merger = PdfWriter()
            for p in thingstoappend:
                merger.append(p)
            merger.write(destinationpath / (saved + ".pdf"))
            saved = ""
            thingstoappend = []
            merger.close()
        else:
            print("All files moved.")
    print("All files moved.")

    
if __name__ == "__main__":
    main()