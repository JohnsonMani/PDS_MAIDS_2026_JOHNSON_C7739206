# Week 5 : Data Input & Output in Python
import pandas as pd

# Opening a File
# Open function to open the file "MyFile1.txt"
# (same directory) in append mode and
file1 = open("MyFile1.txt","a")
file1.close()

# Industry standard practice
with open("MyFile1.txt", "r") as f:
    data = f.read()
    print(data)

# Program to show various ways to read and
# write data in a file.
file1 = open("myfile.txt","w")
L = ["This is Delhi \n","This is Paris \n","This is London \n"]

# \n is placed to indicate EOL (End of Line)
file1.write("Hello \n")
file1.writelines(L)
file1.close() #to change file access modes

file1 = open("myfile.txt","r+")

print("Output of Read function is ")
print(file1.read())
print()

# seek(n) takes the file handle to the nth
# byte from the beginning.
file1.seek(0)

print( "Output of Readline function is ")
print(file1.readline())
print()

file1.seek(0)

# To show difference between read and readline
print("Output of Read(9) function is ")
print(file1.read(9))
print()

file1.seek(0)

print("Output of Readline(9) function is ")
print(file1.readline(9))

file1.seek(0)
# readlines function
print("Output of Readlines function is ")
print(file1.readlines())
print()
file1.close()

# Appending to a file
# Python program to illustrate
# Append vs write mode
file1 = open("myfile.txt","w")
L = ["This is Delhi \n","This is Paris \n","This is London \n"]
file1.writelines(L)
file1.close()

# Append-adds at last
file1 = open("myfile.txt","a")#append mode
file1.write("Today \n")
file1.close()

file1 = open("myfile.txt","r")
print("Output of Readlines after appending")
print(file1.readlines())
print()
file1.close()

# Write-Overwrites
file1 = open("myfile.txt","w")#write mode
file1.write("Tomorrow \n")
file1.close()

file1 = open("myfile.txt","r")
print("Output of Readlines after writing")
print(file1.readlines())
print()
file1.close()

# Using the pandas read_csv() and .to_csv() Functions
data = {
    'CHN': {'COUNTRY': 'China', 'POP': 1398.72, 'AREA': 9596.96, 'GDP': 12234.78, 'CONT': 'Asia'},
    'IND': {'COUNTRY': 'India', 'POP': 1351.16, 'AREA': 3287.26, 'GDP': 2575.67, 'CONT': 'Asia'},
    'USA': {'COUNTRY': 'US', 'POP': 329.74, 'AREA': 9833.52, 'GDP': 19485.39, 'CONT': 'N.America'},
    'PAK': {'COUNTRY': 'Pakistan', 'POP': 205.71, 'AREA': 881.91, 'GDP': 302.14, 'CONT': 'Asia'},
    'GBR': {'COUNTRY': 'UK', 'POP': 66.44, 'AREA': 242.5, 'GDP': 2631.23, 'CONT': 'Europe'}
}
df = pd.DataFrame(data=data).T

# Write a CSV File
df.to_csv('data.csv')

# Read a CSV File
df = pd.read_csv('data.csv', index_col=0)
print(df)

# Write an Excel File
df.to_excel('data.xlsx')

# Read an Excel File
df = pd.read_excel('data.xlsx', index_col=0)
print(df)

# JSON Files
df.to_json('data-columns.json')
df.to_json('data-index.json', orient='index')

# Explain how this would scale in real-world data systems.
# Big files get read in chunks and the steps run on a schedule, not by hand.

# Reflection & Discussion
# Why is exception handling critical in production systems?
# A missing or broken file shouldn't crash the whole program.
# Why should hard-coded file paths be avoided?
# A full path only exists on my laptop, nobody else can run it.
# What problems can occur when importing external datasets?
# Wrong separator or encoding, and numbers coming in as text.
# How does automation improve reproducibility?
# The script does the same steps every time, so anyone gets the same result.
