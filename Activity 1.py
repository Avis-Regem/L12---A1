string=input("Enter a string: ")
char=input("Enter the character you want to find within the string: ")

i=0
count=0
while (i<len(string)):
    if (string[i]==char):
        count=count+1
    i=i+1
print("Your specified character,",char,",appears",count,"time(s) in your string,",string,".")