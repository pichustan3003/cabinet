import json
import os
import configparser
import zipfile
import sys

config = configparser.ConfigParser()

config.read("mnum.ini")

shutupmodule = False

if not os.path.exists("mnum.ini"):

    config["BINARY"] = {
        "EXE":"4D 5A"
    }

    with open('mnum.ini', 'w') as configfile:
        config.write(configfile)

if os.path.exists("fancy.json"):

    with open("fancy.json", "r") as f:

        fancytext = json.load(f)

else:

    with open("fancy.json", "w") as f:

        fancytext = {
            "BINARY":{
                "exe":"Windows Executable Binary"
            }
        }

        json.dump(fancytext, f)

class datastorage:
    
    def jsonvalid(self, file="none.txt"):

        if os.path.exists(file):
            try:
                with open(file, "r") as f:
                    fs = str(json.load(f))
                    json.loads(fs)
                return True
            except ValueError:
                return False
        else:
            return False
    

class ftypedetermin:

    def main(self, file, bytesreq = 16):

        result = self.checkmagnum(file, bytesreq)
        if result: return result
        result = self.guessscripts(file)
        if result: return result
        print("Unfortunatly file type could not be determined it may be either: ")
        print("Not recognised by this script (Raise issue on github)")
        print("Propriatry")
        print("Something like a .txt with no rules on the contents")
        print("Or corrupted")
        print("Maybe just try look up the file extension if it has one!")

    def guessscripts(self, file):

        with open(file, "r") as f:

            filedata = f.readlines()
    
        for j in config["SCRIPT"]:

            if filedata[0].lower().startswith(config["SCRIPT"][j]):
                print(f"This file is most likely a {fancytext["SCRIPT"][j]}")
                return j
        return False

    def checkmagnum(self, file, bytesreq = 16):

        result=None

        with open(file, "rb") as f:

            bytes = f.read(bytesreq)
            bytebuild = ' '.join(f"{b:02x}" for b in bytes).upper()
            passed = False
            for i in config:
                if passed: break

                for m in config[i]:

                    if passed: break

                    if config[i][m]:
                        
                        if bytebuild.startswith(config[i][m]):

                            result = f"{file} is a {fancytext[i][m]}"
                            passed = True
                            break

                        else:
                            
                            pass

        if not result: result="Magic Number Test failed, Either the file isn't recognized yet (If you know what it is raise an issue on github) or it's a pure text file (Like this script)";

        print(result)

        if not passed:
            return False
        else:
            return m # type: ignore
        
class comp:

    def main(self, zip):

        filecontents = self.read(zip)
        msof = self.msofficesuitecheck(filecontents)
        if msof != None:
            print(f"file is a {fancytext["MS365"][msof]}")

    def read(self, zip):
        with zipfile.ZipFile(zip, 'r') as zip_ref:
            print("Contents:")
            print(zip_ref.namelist())  # List of all files in the archive
            return zip_ref.namelist()

    def msofficesuitecheck(self, zipcontents):

        if "word/document.xml" in zipcontents:

            return "docx"
        
        elif "ppt/presentation.xml" in zipcontents:

            return "pptx"
        
        elif "xl/workbook.xml" in zipcontents:

            return "xlsx"
        
        return None


filetype = ftypedetermin()
datstore = datastorage()
compressed = comp()
if __name__ == "__main__":
    compressed.main("Examples\\xlsx2.xlsx")