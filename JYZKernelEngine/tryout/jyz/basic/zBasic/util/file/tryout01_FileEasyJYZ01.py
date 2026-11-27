# -*- coding: utf-8 -*-

'''
Created on 15.11.2026

@author: Fritz Lindhauer
'''

import os
from jyz.basic.zBasic.util.file import *


#sRepoPath = r"C:\1fgl\repo\EclipseOxygen"
sRepoPath = os.getenv("sRLZZZ")
print('sRepoPath (sRLZZZ): ', sRepoPath )

#sFilePathTotal = r"C:\1fgl\repo\EclipseOxygen\Tryout_Jython_Python2\tryout\PYZKernelEngineJAZ\tryout04_LogZZZ.py"
sFilePathTotal=os.path.abspath(__file__)
print('sFilePathTotal:      ', sFilePathTotal)

sProjectPath = FileEasyJYZ.extract_directory_first_byDirectoryPath(sFilePathTotal, sRepoPath)

# Kommt sauber beim python run als Ausdruck heraus 
# print("Pakettiefe: ", iDirectoryDepth)

# So kommt es sauber beim jython run als Ausdruck heraus
# Beim python run Fehlermeldung: SyntaxError: Missing parentheses in call to 'print'
print "ProjektPfad: %s" %sProjectPath


sProjectName = FileEasyJYZ.extract_directory_first_byDirectoryPath(sFilePathTotal, sRepoPath + "\\" + sProjectPath)
print "ProjectName: %s" %sProjectName