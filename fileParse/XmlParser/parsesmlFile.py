import xml.etree.ElementTree as ET
import os
from memory_profiler import profile



class BulkFailureExport:
    def __init__(self):
        self.filePath = "path/to/xml/files"
    def getFilePath(self):
        file_folder = os.getcwd()
        for filename in os.listdir(file_folder):
             if filename.endswith(".xml"):
                file_path = os.path.join(file_folder, filename)
                self.parseXML(file_path)


    def parseXML(xmlFile):
        
        tree = ET.parse(xmlFile)    # create element tree object
        root = tree.getroot()       # get root element
        
        newitems =[]                # cteate empty list of new items
        
        for module in root.findall('.//Module'):
            #model_name = module.tag['name']
            #abi = module.tag['abi']
            print(module.tag)
            print(module.attrib)
            for child in module:
                print(child.tag)
                print(child.attrib)
                for grand_child in child:
                    print(grand_child.tag)
                    print(grand_child.attrib)
                
   
def countListElement(inputList):
     freq = {}
     for item in inputList:
         if item in freq:
             freq[item] += 1
         else:
             freq[item] = 1 
     return freq  
    
fp = open('memory_profiler.log', 'w+')    

@profile(stream=fp)
def my_func():
   a = [1] * (10**6)
   b = [2] * (2 * 10 **4)
   del b
   return a
   
   
def main():
     BFE = BulkFailureExport()
     BFE.getFilePath()
     
     my_list = [1, 1, 1, 5, 5, 3, 1, 3, 3, 1, 4, 4, 4, 2, 2, 2, 2]
     print(countListElement(my_list))
     


if __name__ =="__main__":
     # main()
     my_func()
     my_list = [1, 1, 1, 5, 5, 3, 1, 3, 3, 1, 4, 4, 4, 2, 2, 2, 2]
     print(countListElement(my_list))
     
