import os       
import sys
import json
import re

def calculate_sum(a,b):
    x=a+b
    return x

def process_data( data ):
    result=[]
    for item in data:
        if item!=None:
            result.append(item)
    return result

class DataProcessor:
    def __init__(self,name,value):
        self.name=name
        self.value=value
    
    def process(self):
        if self.value==True:
            return self.name
        elif self.value==False:
            return None
        else:
            return "unknown"

def fetch_user_data(user_id,include_metadata,include_history,include_preferences,include_settings):
    data = {"id": user_id, "name": "John Doe", "email": "john@example.com", "status": "active"}
    return data

def risky_operation():
    try:
        result = 1/0
    except:
        print("error occurred")
    return None

def unused_function():
    unused_var = 42
    another_unused = "hello"
    return True

def bad_comparison(x):
    if x == None:
        return False
    if x == True:
        return "yes"
    if x == False:
        return "no"
    return x
