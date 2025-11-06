from django.shortcuts import render

from django.http import HttpResponse

def prime_check(request):
    res1=0
    if request.method=='POST':
        n=request.POST.get('n')
        n=int(n)
        def prime(n):
            if n<=1:
                return False
            return True if all(True if n % i != 0 else False for i in range(2, n // 2 + 1)) else False
        if prime(n):
            res1="Prime number"
        else:
            res1="Not prime number"
        d={'res1':res1}
        return render(request,'numbers.html',d)
    
def even_odd(request):
    res2=None
    if request.method=='POST':
        n = int(request.POST.get('n'))
        
        if n%2==0:
            res2="Even number"
        else:
            res2="Odd number"
        d={'res2':res2}
        return render(request,'numbers.html',d)
        
def palindrome(request):
    res3=None
    if request.method=='POST':
        n = int(request.POST.get('n'))
        
        def pali(n,rev=0):
            if n==0:
                return rev
            rev=rev*10+n%10
            return pali(n//10,rev)
        print(n)
        if n==pali(n):
            res3="Palindrome"
        else:
            res3="Not palindrome"
        d={'res3':res3}
        return render(request,'numbers.html',d)
        
def harshad_number(request):
    res4=0
    if request.method=='POST':
        n = int(request.POST.get('n'))
        def addi(n,tot=0):
            if n==0:
                return tot
            rem=n%10
            return addi(n//10,tot+rem)
        if n%addi(n)==0:
            res4="Harshad Number"
        else:
            res4="Not Harshad Number"
        d={'res4':res4}
        return render(request,'numbers.html',d)

def perfect_number(request):
    res5=None
    if request.method=='POST':
        n = int(request.POST.get('n'))
        def snack(n,i=1):
            if n==0:
                return 1
            if i>=n//2+1:
                return 0
            if n%i==0:
                return i+snack(n,i+1)
            else:
                return snack(n,i+1)
        if n==snack(n):
            res5="Perfect Number"
        else:
            res5="Not Perfect Number"
        d={'res5':res5}
        return render(request,'numbers.html',d)
            
def strong_number(request):
    res6=None
    if request.method=='POST':
        n = int(request.POST.get('n'))
        def fact(n):
            if n==0:
                return 1
            return n*fact(n-1)
        def techbee(n,tot=0):
            if n==0:
                return tot
            rem=n%10
            return techbee(n//10,tot+fact(rem))
        if n==techbee(n):
            res6="Strong Number"
        else:
            res6="Not Strong Number"
        d={'res6':res6}
        return render(request,'numbers.html',d)

def armstrong(request):
    res7=None
    if request.method=='POST':
        n = int(request.POST.get('n'))
        pow=len(str(n))
        def armi(n,pow,tot=0):
            if n==0:
                return tot
            rem=n%10
            return armi(n//10,pow,tot+rem**pow)
        if n==armi(n,pow):
            res7="Armstrong"
        else:
            res7="Not Armstrong"
                
                
        d={'res7':res7}
        return render(request,'numbers.html',d)   

def disarium(request):
    res8=None
    if request.method=='POST':
        n = int(request.POST.get('n'))
        pow=len(str(n))
        def armi(n,pow,tot=0):
            if n==0:
                return tot
            rem=n%10
            return armi(n//10,pow-1,tot+rem**pow)
        if n==armi(n,pow):
            res8="Disarium"
        else:
            res8="Not Disarium"
                
                
        d={'res8':res8}
        return render(request,'numbers.html',d)   
    
       
def automorphic(request):
    res9=None
    if request.method=='POST':
        n = int(request.POST.get('n'))

        powi=n**2
        
        if str(n)==str(powi)[-len(str(n)):]:
            res9="Automorphic"
        else:
            res9="Not Automorphic"
                
                
        d={'res9':res9}
        return render(request,'numbers.html',d)      
        
def emirp(request):
    res10=None
    if request.method=='POST':
        n = int(request.POST.get('n'))

        rev=int(str(n)[::-1])
        def prime(n):
            if n<=1:
                return False
            return True if all(True if n % i != 0 else False for i in range(2, n // 2 + 1)) else False
        
        if prime(n) and prime(rev) and n!=rev:
            res10="Emirp Number"
        else:
            res10="Not Emirp Number"
                
                
        d={'res10':res10}
        return render(request,'numbers.html',d)    
    
def abundant(request):
    res11 = None
    if request.method == 'POST':
        n = int(request.POST.get('n'))
        s = sum(i for i in range(1, n) if n % i == 0)
        if s > n:
            res11 = "Abundant Number"
        else:
            res11 = "Not Abundant Number"
        d={'res11':res11}
    return render(request, 'numbers.html',d)

def deficient(request):
    res12 = None
    if request.method == 'POST':
        n = int(request.POST.get('n'))
        s = sum(i for i in range(1, n) if n % i == 0)
        if s < n:
            res12 = "Deficient Number"
        else:
            res12 = "Not Deficient Number"
        d={'res12':res12}
    return render(request, 'numbers.html',d)
    
        
        
        
        
        
        
        
        
        
        
def numbers(request):
    return render(request,'numbers.html')
