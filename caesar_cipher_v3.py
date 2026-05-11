#v3 - Final CLI Version

def caesar_encrypter():
    while True:
        choice=input("Please choose: Encrypt (e) , Decrypt(d) , Quit (q): ")
        if choice=="e":
            para_message=input("Enter your message: ") 
            para_key=int(input("Enter the encryption key (number of shifts): "))
            print(caesar_cipher(para_message,para_key))
        if choice=="d":
            para_message=input("Enter your message: ") 
            para_key=int(input("Enter the decryption key (number of shifts): "))*-1
            print(caesar_cipher(para_message,para_key))
        if choice=="q":
            break
    print("Thank you for using caesar encrypter")



def caesar_cipher(message,key):
    
    encrypted_message=""
    
    for character in message:
        if character.isupper():
            if ord(character)+key>ord("Z"):
                remainder=ord(character)+key-ord("Z")
                encrypted_message=encrypted_message+chr(ord("A")+remainder-1)
            elif ord(character)+key < ord("A"):          
                remainder=ord("A")-(ord(character)+key)  
                encrypted_message=encrypted_message+chr(ord("Z")-remainder+1)
            else:
                encrypted_message=encrypted_message+chr(ord(character)+key)

        elif character.islower():
            if ord(character)+key>ord("z"):
                remainder=ord(character)+key-ord("z")
                encrypted_message=encrypted_message+chr(ord("a")+remainder-1)
            elif ord(character)+key < ord("a"):          
                remainder=ord("a")-(ord(character)+key)  
                encrypted_message=encrypted_message+chr(ord("z")-remainder+1)
            else:
                encrypted_message=encrypted_message+chr(ord(character)+key)

        else:
            encrypted_message=encrypted_message+character
    
    return encrypted_message


caesar_encrypter()

        






