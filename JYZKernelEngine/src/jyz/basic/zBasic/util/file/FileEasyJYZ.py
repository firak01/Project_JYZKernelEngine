# -*- coding: utf-8 -*-

'''
Created on 17.11.2026

@author: Fritz Lindhauer
'''
import os

# Hier käme die vor der Klasse definerte Methode hin, die dann zur staticMethod wird, bei der Methodic mit staticmethod(computePackageDepth)
# def computePackageDepth(sFilePath, sProjectPath):
def test4staticMethod():
    print("import gemacht: " + os.path.abspath(__file__)) 
    
# Die eigentliche Klasse
class FileEasyJYZ(object):
    
    def __init__(self):
            pass
               
    # Methodik wenn die Methode vorher, oben schon definert ist
    # computePackageDepth = staticmethod(computePackageDepth) 
    test4staticMethod = staticmethod (test4staticMethod())
    
    # Hier aber besser (auch weil Java ähnlicher) mit dem Decorator zu arbeiten
    @staticmethod    
    def extract_directory_firstBehind_byDirectoryPath(sFilePathTotal, sFilePathPrefix):
        """
        Hole das erste Verzeichnis nach dem angegebenen Pfad.
        """
        # Gemeinsamen Anfang entfernen
        sRemaining = sFilePathTotal[len(sFilePathPrefix):]

        # Am Trennzeichen aufteilen
        sDelimiter="\\"
        aParts = sRemaining.split(sDelimiter)

        # Das erste richtige Element zurückgeben
        # irgendwie ist das erste Element 'str:', darum nicht 0 sondern index 1
        if len(aParts) >= 2:
            return aParts[1]

        return None
    
    # Hier aber besser (auch weil Java ähnlicher) mit dem Decorator zu arbeiten
    @staticmethod    
    def extract_path_behind_byDirectoryPath(sFilePathTotal, sFilePathPrefix):
        """
        Hole die Verzeichnisse nach dem angegebenen Pfad.
        """
        sReturn = None
        
        # Gemeinsamen Anfang entfernen
        # sRemaining = sFilePathTotal[len(sFilePathPrefix):]
        sRemaining = sFilePathTotal.lstrip(sFilePathPrefix)

        # Am Trennzeichen aufteilen
        sDelimiter="\\"
        aParts = sRemaining.split(sDelimiter)

        # Den zusammengesetzten Pfad der übrigen Pfadelemente zurückgeben.  
        if len(aParts) >= 1:
            icount=0
            for sPart in aParts:
                if(icount>=1):
                    sReturn = sReturn + "\\" + sPart
                else:
                    sReturn = sPart
                                         
                icount+=1
           
        return sReturn
    