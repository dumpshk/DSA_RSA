import socket
p=3
q=11
n=p*q
phi=(p-1)*(q-1)
e=3
d=pow(e,-1,phi)
print("Public key: (e,n):", (e,n))
def hash_function(message):
    return sum(ord(c) for c in message)%n
message=input("Enter the message to send: ")
h=hash_function(message)
sign=pow(h,d,n)
print("Signature:", sign)
s=socket.socket()
s.connect(("localhost",7000))
data=message+"|"+str(sign)
s.send(data.encode())
s.close()

