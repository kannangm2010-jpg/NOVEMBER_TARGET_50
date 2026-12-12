numbers = [94,96,97, 11, 12, 12, 22, 22, 25, 25, 64, 64]
print(numbers)
for i in (numbers):
    k=True
    for j in range(len(numbers)-1):
        if numbers[j]>numbers[j+1]:
                k=False
                numbers[j+1],numbers[j]=numbers[j],numbers[j+1]
    if k:
        break
print(numbers)



numbers = [94,96,97, 11, 12, 12, 22, 22, 25, 25, 64, 64]
print(numbers)
for i in range(len(numbers)-1):
    k=True
    for j in range((len(numbers)-1)-i):
        if numbers[j]>numbers[j+1]:
            k=False
            numbers[j+1],numbers[j]=numbers[j],numbers[j+1]
    if k:
        break
print(numbers)
           

"""---------B. WeirdSort--------------------------------------------------------------

B. WeirdSort
time limit per test2 seconds
memory limit per test256 megabytes
You are given an array a
 of length n
.

You are also given a set of distinct positions p1,p2,…,pm
, where 1≤pi<n
. The position pi
 means that you can swap elements a[pi]
 and a[pi+1]
. You can apply this operation any number of times for each of the given positions.

Your task is to determine if it is possible to sort the initial array in non-decreasing order (a1≤a2≤⋯≤an
) using only allowed swaps.

For example, if a=[3,2,1]
 and p=[1,2]
, then we can first swap elements a[2]
 and a[3]
 (because position 2
 is contained in the given set p
). We get the array a=[3,1,2]
. Then we swap a[1]
 and a[2]
 (position 1
 is also contained in p
). We get the array a=[1,3,2]
. Finally, we swap a[2]
 and a[3]
 again and get the array a=[1,2,3]
, sorted in non-decreasing order.

You can see that if a=[4,1,2,3]
 and p=[3,2]
 then you cannot sort the array.

You have to answer t
 independent test cases.

Input
The first line of the input contains one integer t
 (1≤t≤100
) — the number of test cases.

Then t
 test cases follow. The first line of each test case contains two integers n
 and m
 (1≤m<n≤100
) — the number of elements in a
 and the number of elements in p
. The second line of the test case contains n
 integers a1,a2,…,an
 (1≤ai≤100
). The third line of the test case contains m
 integers p1,p2,…,pm
 (1≤pi<n
, all pi
 are distinct) — the set of positions described in the problem statement.

Output
For each test case, print the answer — "YES" (without quotes) if you can sort the initial array in non-decreasing order (a1≤a2≤⋯≤an
) using only allowed swaps. Otherwise, print "NO".

Example
InputCopy
6
3 2
3 2 1
1 2
4 2
4 1 2 3
3 2
5 1
1 2 3 4 5
1
4 2
2 1 4 3
1 3
4 2
4 3 2 1
1 3
5 2
2 1 2 3 3
1 4
OutputCopy
YES
NO
YES
YES
NO
YES"""

o=int(input())
for i in range(o):
    n, k = map(int, input().split())
    a = list(map(int, input().split()))
    p=set(map(int, input().split()))
    for i in range(n-1):
        for j in range((n-1)-i):
            if a[j]>a[j+1] and j+1 in p:
                a[j+1],a[j]=a[j],a[j+1]

    if a==sorted(a):
        print("YES")
    else:
        print("NO")
