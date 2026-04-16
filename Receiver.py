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
r=socket.socket()
r.bind(("localhost",7000))
r.listen(1)
conn,addr=r.accept()
data=conn.recv(1024).decode()
message,sign=data.split("|")
print("Received message:", message)
print("Receiver signature:", sign)
h=hash_function(message)
sign=int(sign)
h1=pow(sign,e,n)
if h1==h:
    print("Signature is valid.")
else:
    print("Signature is invalid.")
conn.close()
r.close()

