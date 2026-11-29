# -*- coding: utf-8 -*-

'''
Created on 15.11.2026

@author: Fritz Lindhauer
'''

import os
from jyz.basic.zBasic.reflection import *
from jyz.basic.zBasic.util.datatype.string import *
from jyz.basic.jython.jazkernel.ConfigKernelJYZ import ConfigKernelJYZ
from jyz.basic.zBasic.util.file.FileEasyJYZ import FileEasyJYZ


# Hier käme die vor der Klasse definerte Methode hin, die dann zur staticMethod wird, bei der Methodic mit staticmethod(computePackageDepth)
# def computePackageDepth(sFilePath, sProjectPath):
def test4staticMethod():
    print("import gemacht: " + os.path.abspath(__file__)) 
    
# Die eigentliche Klasse
class ReflectWorkspaceJYZ(object):
    
    def __init__(self):
            pass
               
    # Methodik wenn die Methode vorher, oben schon definert ist
    # computePackageDepth = staticmethod(computePackageDepth) 
    test4staticMethod = staticmethod (test4staticMethod())
    
     # Hier aber besser (auch weil Java ähnlicher) mit dem Decorator zu arbeiten
    @staticmethod    
    def computeClassDepth(sFilePathTotal, sProjectPath):
        """
        Berechnet die Verzeichnistiefe einer Python-Datei
        relativ zum Projektverzeichnis.
    
        Die Verzeichnisse werden gezählt, nicht die Datei selbst.
        """
        
        sRelativePath = os.path.relpath(sFilePathTotal, sProjectPath)
    
        sDirectory = os.path.dirname(sRelativePath)
    
        # da wir von der Datei passt das
        if not sDirectory:
            return 0
    
        return len(sDirectory.split(os.sep))
    
    # Hier aber besser (auch weil Java ähnlicher) mit dem Decorator zu arbeiten
    @staticmethod    
    def computePackageDepth(sFilePathTotal, sProjectPath):
        """
        Berechnet die Verzeichnistiefe einer Python-Datei
        relativ zum Projektverzeichnis.
    
        Die Verzeichnisse werden gezählt plus die angegebene Datei selbst.
        """
        
        iClassDepth=ReflectWorkspaceJYZ.computeClassDepth(sFilePathTotal, sProjectPath)
        
        #da wir von einer Datei ausgehen, müssen wir den wert um 1 erhöhen
        return iClassDepth+1
    
    @staticmethod
    def computeProjectName(sFilePathTotal, sRepoPath=None):
        '''
        Berechne den Namen des "Eclipse-Projekts" anhand eines Dateipfads
        '''
        sReturn = None
        
        if sRepoPath is None:
            sRepoPath = ConfigKernelJYZ.getPathRepositoryLocal()
        
        sProjectPathComputed = ReflectWorkspaceJYZ.computeProjectPath(sFilePathTotal, sRepoPath)
        sProjectNameComputed = StringJYZ.right(sProjectPathComputed, "\\", False)
        sReturn = sProjectNameComputed
           
        return sReturn
    
    @staticmethod
    def computeProjectPath(sFilePathTotal, sRepoPath=None):
        '''
        Berechne den Namen des "Repo Pfads zum Eclipse Projekt" anhand eines Dateipfads
        '''
        sReturn = None
        
        if sRepoPath is None:
            sRepoPath = ConfigKernelJYZ.getPathRepositoryLocal()
        
        sRemaining = FileEasyJYZ.extract_path_behind_byDirectoryPath(sFilePathTotal, sRepoPath)
        
        # Am Trennzeichen aufteilen
        sDelimiter="\\"
        aParts = sRemaining.split(sDelimiter)

        # Den zusammengesetzten Pfad der übrigen Pfadelemente zurückgeben. 
        # Aber wenn src, test, tryout als Pfadteil erscheint ist der Projektpfad komplett
        sReturn = '' 
        if len(aParts) >= 1:
            icount=0
            for sPart in aParts:
                if(sPart=='src' or sPart=='tryout' or sPart=='test'):
                     return sReturn
                 
                if(icount>=1):
                    sReturn = sReturn + "\\" + sPart
                else:
                    sReturn = sPart
                                         
                icount+=1
           
        return sReturn
    
    
    @staticmethod
    def computeRepoProjectName(sFilePathTotal, sRepoPath=None):
        '''
        Berechne den Namen des Repo-Projekts anhand eines Dateipfads
        '''
        sReturn = None
        
        if sRepoPath is None:
            sRepoPath = ConfigKernelJYZ.getPathRepositoryLocal()
        
        sReturn = FileEasyJYZ.extract_directory_firstBehind_byDirectoryPath(sFilePathTotal, sRepoPath)
        
        return sReturn
    
    
    @staticmethod
    def computWorkspaceDepth(sFilePathTotal, sProjectPath):
        iPackageDepth = ReflectWorkspaceJYZ.computePackageDepth(sFilePathTotal, sProjectPath)
        iPackageDepth += 1
        return iPackageDepth
    

        
        