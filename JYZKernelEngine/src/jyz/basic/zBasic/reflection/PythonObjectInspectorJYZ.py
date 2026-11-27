# -*- coding: utf-8 -*-

'''
Created on 27.11.2026

@author: Fritz Lindhauer
'''

import inspect

class PythonObjectInspectorJYZ:

    def __init__(self, obj):
        self.obj = obj

    def getMethodNames(self):
        result = []

        for name in dir(self.obj):
            attribute = getattr(self.obj, name)

            if callable(attribute):
                result.append(name)

        return result

    def getMethodInfo(self, name):
        method = getattr(self.obj, name)

        if not callable(method):
            return None

        try:
            argspec = inspect.getargspec(method)

            return {
                "name": name,
                "args": argspec.args,
                "defaults": argspec.defaults,
                "varargs": argspec.varargs,
                "keywords": argspec.keywords,
                "doc": inspect.getdoc(method)
            }

        except TypeError:
            return {
                "name": name,
                "doc": inspect.getdoc(method)
            }