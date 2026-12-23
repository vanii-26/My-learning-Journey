# # arr1=[[10,20],[30,40]]
# # arr2=[[1,2],[3,4]]
# # for i in range(len(arr1)):
# #     for j in range(len(arr1)):
# #         print(arr1[i][j]+arr2[i][j],end=" ")
# # print()

# #print the number of even numbers in an array
# arr=[[1,2],[3,4]]
# count=0
# for i in range(len(arr)):
#     for j in range(len(arr)):
#         if arr[i][j]%2==0:
#             count+=1
# print(count)

#print only diagonal elements
arr=[[1,2,3],[4,5,6],[7,8,9]]
for i in range(len(arr)):
    for j in range(len(arr)):
        if i==j:
            print(arr[i][j])
