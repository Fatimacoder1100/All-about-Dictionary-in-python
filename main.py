#Dictionaries
#Duplicate values removing from dictionary
students_data = {'id1':
    {'name': ['Fatima'],
     'class': ['V'],
     'subject_integration': ['Maths','Science','English']
     },

'id2':
{'name': ['Ayesha'],
 'class': ['V'],
 'subject_integration': ['Maths','Science','English']
 },

'id3':
{'name': ['Ali'],
 'class': ['V'],
 'subject_integration': ['Maths','Science','English']
 },

'id4':
{'name': ['Fatima'],
 'class': ['V'],
 'subject_integration': ['Maths','Science','English']
 }

}
result = {}

for key,value in students_data.items():
    if value not in result.values():
        result[key] = value
print(result)