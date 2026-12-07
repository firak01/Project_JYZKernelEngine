# -*- coding: utf-8 -*-

'''
Created on 22.11.2026

@author: Fritz Lindhauer
'''

class HelloTryout_ClassWithConstructorPYZ:  
    sName=''      
    def __init__(self, sNameIn=''):
      if sNameIn!='':
        self.sName=sNameIn
      else:
        self.sName='n.n.'
    
    def compute(self, sName):
        return "Tryout: Hallo " + sName
    
    def getName(self):
        return self.sName
        
    
# Code zum Test am Schluss, nur wenn diese Klasse direkt gestartet wird
if __name__ == "__main__":
    #Instanziere die Klasse mit dem passenden Namen
    hallo = HelloTryout_ClassWithConstructorPYZ()
    erg01 = hallo.compute('Welt')
    print(erg01) 
    
   
    
    