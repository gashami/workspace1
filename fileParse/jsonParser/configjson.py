import json

def readJsonFile(jsonFile):
    
    with open(jsonFile, 'r') as f:
         data = json.load(f) # convert json data to python object
    print(data)
    result = json.dumps(data, indent=4)
    print(result)
    for i in data['emp_details']:
        print(i)
    
    
    
def main():
    jsonFile = 'jsonData.json'
    readJsonFile(jsonFile)
   
   
   
if __name__ == '__main__':
     main()
