table=0
while table <= 10:
    num= 0
    row= ""
    while num <=10:
         row += str(table*num) + " "
         num +=1
    print(row.strip())
    table += 1