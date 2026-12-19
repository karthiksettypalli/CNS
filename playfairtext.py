def generate_key_matrix(key): 
    key = key.upper().replace("J", "I") 
    matrix = [] 
    used = set() 
 
    for char in key: 
        if char.isalpha() and char not in used: 
            used.add(char) 
            matrix.append(char) 
 
    for char in "ABCDEFGHIKLMNOPQRSTUVWXYZ":   # J is omitted 
        if char not in used: 
            used.add(char) 
            matrix.append(char) 
 
    return [matrix[i:i+5] for i in range(0, 25, 5)] 
 
def find_position(matrix, char): 
    for i in range(5): 
        for j in range(5): 
            if matrix[i][j] == char: 
                return i, j 
 
def prepare_text(text): 
    text = text.upper().replace("J", "I") 
    text = ''.join([c for c in text if c.isalpha()]) 
 
    prepared = "" 
    i = 0 
    while i < len(text): 
        a = text[i] 
        b = "" 
        if i + 1 < len(text): 
            b = text[i + 1] 
 
        if a == b: 
            prepared += a + "X" 
            i += 1 
        else: 
            prepared += a 
            if b: 
                prepared += b 
            i += 2 
 
    if len(prepared) % 2 != 0: 
        prepared += "X" 
 
    return prepared 
 
def encrypt_playfair(text, key): 
    matrix = generate_key_matrix(key) 
    text = prepare_text(text) 
    cipher = "" 
 
    for i in range(0, len(text), 2): 
        a, b = text[i], text[i+1] 
        row1, col1 = find_position(matrix, a) 
        row2, col2 = find_position(matrix, b) 
 
        if row1 == row2:  # Same row 
            cipher += matrix[row1][(col1 + 1) % 5] 
            cipher += matrix[row2][(col2 + 1) % 5] 
 
        elif col1 == col2:  # Same column 
            cipher += matrix[(row1 + 1) % 5][col1] 
            cipher += matrix[(row2 + 1) % 5][col2] 
 
        else:  # Rectangle rule 
            cipher += matrix[row1][col2] 
            cipher += matrix[row2][col1] 
 
    return cipher 
 
def decrypt_playfair(text, key): 
    matrix = generate_key_matrix(key) 
    plain = "" 
 
    for i in range(0, len(text), 2): 
        a, b = text[i], text[i+1] 
        row1, col1 = find_position(matrix, a) 
        row2, col2 = find_position(matrix, b) 
 
        if row1 == row2:  # Same row 
            plain += matrix[row1][(col1 - 1) % 5] 
            plain += matrix[row2][(col2 - 1) % 5] 
 
        elif col1 == col2:  # Same column 
            plain += matrix[(row1 - 1) % 5][col1] 
            plain += matrix[(row2 - 1) % 5][col2] 
 
        else:  # Rectangle rule 
            plain += matrix[row1][col2] 
            plain += matrix[row2][col1] 
 
    return plain 
# Example usage 
key = input("Enter key: ") 
plaintext = input("Enter plaintext: ") 
encrypted = encrypt_playfair(plaintext, key) 
print("Encrypted Text:", encrypted) 
decrypted = decrypt_playfair(encrypted, key) 
print("Decrypted Text:", decrypted)