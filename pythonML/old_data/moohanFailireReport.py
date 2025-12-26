import csv
import xml.etree.ElementTree as ET

mudule_summary = {}
def parseXML(xmlFile):
    
    # Create element tree object
    tree = ET.parse(xmlFile)

    # get root element
    root = tree.getroot()

    # Create empyt list for new items
    itemsList = []

    for module in root.findall('./Module'):
        module_name = module.attrib['name']
        abi = module.attrib['abi']
        print(module_name)
        print(abi)


def main():
    parseXML("test_result.xml")  

if __name__ == '__main__':
    main()   