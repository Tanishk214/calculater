S=input()
if '+' in S:
    A,B=S.split('+')
    print(int(A) + int(B))
elif '-' in S:
    A,B=S.split('-')
    print(int(A) - int(B))  
elif '*' in S:
    A,B=S.split('*')
    print(int(A) * int(B))        
elif '/' in S:
    A,B=S.split('/')
    print(int(A) // int(B))    
elif '^' in S:
    A,B=S.split('^')
    print(int(A) ** int(B))                
elif '%' in S:
    A,B=S.split('%')
    print(int(A) % int(B))        