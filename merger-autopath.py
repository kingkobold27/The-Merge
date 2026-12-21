from pypdf import PdfWriter
from pathlib import Path
import shutil


def main():
    filepath = input("Copy and paste filepath here: ")

    path = Path(filepath)

    #uses filepath to determine where final folder is and uses it for the writer
    destinationpath = path.parent / "final"

    #makes sure that the directory exists, if not, make one
    destinationpath.mkdir(parents=True, exist_ok=True)

    saved = ""

    array = []

    thingstoappend = []

    #lambda sort to check for alphabetical and numeric sort
    files = sorted(path.iterdir(), key=lambda x: (x.stem.split("-")[0], int(x.stem.split("-")[1]) if "-" in x.stem else 0))

    for pdf in files: 
        #makes sure that the files in directory are pdfs and also are files
        if not pdf.is_file() or pdf.suffix.lower() != ".pdf":
            continue
        
        #array is the name of the pdf split on the "-" (this works with the RIT DigiLab system)
        array = pdf.name.split("-") 

        #file that does not need to be merged is encountered
        if "-" not in pdf.stem:
            #checks if array has things to append
            if len(thingstoappend) > 0:
                merger = PdfWriter()
                for p in thingstoappend:
                    merger.append(p)
                merger.write(destinationpath / (saved + ".pdf"))
                thingstoappend = []
                saved = ""
                merger.close()
            #copy things into destination
            shutil.copy2(pdf, destinationpath / pdf.name)

        #if saved is smpty, append to append array and save current pdf 
        elif saved == "":
            thingstoappend.append(str(pdf))
            saved = array[0]

        #if the name of the pdf before "-" is the same, append to array and save current pdf
        elif array[0] == saved:
            thingstoappend.append(str(pdf))
            saved = array[0]
        #if the name of the pdf does not match the saved pdf, it writes to the merger and makes the new merged pdf
        elif array[0] != saved:
            merger = PdfWriter()
            for p in thingstoappend:
                merger.append(p)
            merger.write(destinationpath / (saved + ".pdf"))
            saved = array[0]
            thingstoappend = []
            thingstoappend.append(str(pdf))
            merger.close()

    #this is a last check to make sure that everything is sent to the destination
    #also notably, the ".pdf" is not added to files already containing "pdf" as in the single pdfs
    else:
        if len(thingstoappend) > 0:
            merger = PdfWriter()
            #merger is the writer
            for p in thingstoappend:
                merger.append(p)
                #for each item in array, add pdf to merger
            merger.write(destinationpath / (saved + ".pdf"))
            #write each item in merger to the destination as PDFNAME.pdf
            saved = ""
            #empty saved and thingstoappend
            thingstoappend = []
            merger.close()
            #always close your stuff :)
        else:
            print("All files moved.")
    print("All files moved.")

    
if __name__ == "__main__":
    main()