# A school stores classroom data:\classes = [["Math", [30, 35]], ["Science", [25, 28]]]
'''Scenario:
●
Create a deep copy of this structure.
●
Modify student count in original.
Task:
●
Prove that copied data remains unchanged.
●
Explain why deep copy is required here.'''

from copy import deepcopy

classes = [["Math", [30, 35]], ["Science", [25, 28]]]
classes_backup = deepcopy(classes)

classes[0][1][0] = 40

print("Original:", classes)
print("Backup:", classes_backup)
