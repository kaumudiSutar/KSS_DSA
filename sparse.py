a=[[1,0,0],[0,0,0],[0,0,1]]
zero_count=0
for i in range(3):
    for j in range(3):
        if a [i][j]==0 :
            zero_count+=1
print(zero_count)            
total_element=i*j
if zero_count > total_element/2:
    print ("the matrix is sparse matrix")
else:
    print("the matrix is not sparse matrix")

        