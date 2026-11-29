# -*- coding: utf-8 -*-

'''
Created on 15.11.2026

@author: Fritz Lindhauer
'''

import os

# Hier käme die vor der Klasse definerte Methode hin, die dann zur staticMethod wird, bei der Methodic mit staticmethod(computePackageDepth)
# def computePackageDepth(sFilePath, sProjectPath):
def test4staticMethod():
    print("import gemacht: " + os.path.abspath(__file__))  
    
# Die eigentliche Klasse
class StringJYZ(object):
    
    def __init__(self):
            pass
               
    # Methodik wenn die Methode vorher, oben schon definert ist
    # computePackageDepth = staticmethod(computePackageDepth) 
    test4staticMethod = staticmethod (test4staticMethod())
    
    # Hier aber besser (auch weil Java ähnlicher) mit dem Decorator zu arbeiten
    @staticmethod
    def right(sString, sToFind, bExactMatch=True):
        """
        Analog zu LotusScript.

        Gibt den String rechts vom letzten Vorkommen
        des Suchstrings zurück.

        Rückgabe:
        - None, wenn sString None oder leer ist
        - None, wenn sToFind nicht gefunden wird
        - "", wenn sToFind leer ist
        - Teilstring rechts vom letzten Vorkommen
        """

        sReturn = None

        # Prüfen, ob der Ausgangsstring leer ist
        if sString is None or sString == "":
            return sReturn

        # Leerer Suchstring
        if sToFind is None or sToFind == "":
            return ""

        # Exakte Suche
        if bExactMatch:
            iIndex = sString.rfind(sToFind)

        # Suche ohne Beachtung der Groß-/Kleinschreibung
        else:
            sStringLCase = sString.lower()
            sToFindLCase = sToFind.lower()

            iIndex = sStringLCase.rfind(sToFindLCase)

        # Suchstring nicht gefunden
        if iIndex <= -1:
            return sReturn

        # Länge des Suchstrings aufaddieren
        iIndex = iIndex + len(sToFind)

        # Teilstring rechts vom Suchstring
        sReturn = sString[iIndex:]

        return sReturn
