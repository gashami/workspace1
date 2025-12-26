from zipfile import ZipFile
from glob import glob

#Extract any file archive file in the current directory with extensions of 'zip'

def extractZipFile():
    for z in glob('*.zip'):
        ZipFile(z).extractall()
