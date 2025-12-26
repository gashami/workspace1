from configparser import ConfigParser
config = ConfigParser()

#create config ini file
def WriteIniFile(configFile):
    config['section1'] = {'key1' : 'value1', 'key2' : 'value2' ,'key3' : 'value3'}
    config['section2'] = {}
    config['section2'] = {'key4' : 'value4', 'key5' : 'value5'}
    config['section2'] = {'key6' : 'value6', 'key7' : 'value7'}

    with open(configFile, 'w') as configfile:
        config.write(configfile)

def ReadIniFile(configFile):
    config.read(configFile)
    sectionName = config.sections()
    print(f'section names: {sectionName}')
    
    for op in sectionName:
        print(f'keys Name : {config.options(op)}  \n')
        for value in config.options(op):
             print(f' value names:  {value} ' ) #{config[sectionName].get(value)} ')
             
    
    #print(config.sections())
    #print(f'options: {config.options("SECTION1")}')
    #print(f'options: {config.options("Menu")}')

def printKeyValue(configFile):
    config.read(configFile)
    print('\nsections %s \n' % config.sections())
    if 'Menu' in config:
        print('Menu section does exist in config.')
     
    for section in config:
        print('\nsection %s \n' % section)
        for key, value in config[section].items():
             print('%s : %s' % (key, value))
             #print('Key: %s \t\t\t Value: %s"' % (key, value))
         
def getSpecificDataType(configFile):
    config.read(configFile)
    
    print(config['Menu'].get('TextFont'))
    print(config['Menu'].getint('TextSize'))
    print(config['Menu'].getfloat('StepValue'))
    print(config['DEFAULT_TEST'].getboolean('Enabled'))    
        
def main():
   configFile = 'test_configfile.ini'
   #WriteIniFile(configFile)
   #ReadIniFile(configFile)
   #printKeyValue(configFile)
   getSpecificDataType(configFile)
  
if __name__ == "__main__":
    main()
