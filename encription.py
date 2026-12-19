n="1"
while n=="1":
    text=input("Enter plaintext: ")
    shift=int(input("Enter shift value: "))
    encrypted=""
    for ch in text:
        if ch.islower():
            encrypted+=chr((ord(ch)-97 + shift)%26+97)
        elif ch.isupper():
            encrypted+=chr((ord(ch)-65+shift)%26+65)
        else:
            encrypted+=ch
        
    print("Encrypted text:",encrypted)
    decrypted="" 
    for ch in encrypted:
        if ch.islower():
            decrypted+=chr((ord(ch)-97-shift)%26+97)
        elif ch.isupper():
            decrypted+=chr((ord(ch)-65-shift)%26+65)
        else:
            decrypted+=ch

    print("Decrypted text:",decrypted)
    n=input("Enter 1 to repeat the process: ")