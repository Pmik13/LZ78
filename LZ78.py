import re

def code():
    with open("code.txt", "r", encoding="utf-8") as file:
        text = file.read()
    print("\033[33m" + text + "\033[0m")
    dictionary=[""]
    coded_text = ""
    i = 0
    round = 0
    
    last_word = 0
    #wabba-wabba-wabba-woo-woo-woo

    def check(text, last, dictionary): #zwraca id najdluzszego slowa pasującego

        while(len(text) >= 0 ):
            last_word = last
            while(last_word >= 0):
                if(text == dictionary[last_word]):
                    # print(dictionary[last_word])
                    return int(last_word)
                last_word -= 1 
            text = text[:-1] #usuwamy ostatni znak


    while(i < len(text) ):
        round += 1
        if(len(text[i:])== 1):
            coded_line = "(" + str(0) + ",k(" + str(text[i+len(dictionary[0])]) + "))"
            print("\033[35m" + coded_line + "\033[0m")
        else:
            word_id = int(check(text[i:], last_word, dictionary)) #zaczynamy szukanie od najdłuższych słów czyli tych ostatnio dodanych
            last_word += 1
            dictionary.append(dictionary[word_id] + text[i+len(dictionary[word_id])])
            # print(dictionary) #wypisuje 
            #print("(" + str(word_id) + ",k(" + str(text[i+len(dictionary[word_id])]) + "))")
            coded_line = "(" + str(word_id) + ",k(" + str(text[i+len(dictionary[word_id])]) + "))"
            print("\033[35m" + coded_line + "\033[0m   \033[34m" + str(round) + " = " + dictionary[-1] +"\033[0m \033[33m"+  text[i +len(dictionary[-1]):] + "\033[0m")
        print(dictionary )
        coded_text += coded_line + '\n'
        i += len(dictionary[last_word])
    return coded_text

def decode():
    with open("decode.txt", "r", encoding="utf-8") as file:
        coded_text = file.read()
    lines = coded_text.splitlines()
    decoded_text = ""
    dictionary=[""]
    i = 0
    while(i < len(lines)):
        if(i < len(lines) -1):
            task = lines[i]
            match_id = re.search(r'\(([^,]+),', task)
            word_id = int(match_id.group(1))
            #print(word_id)
            match_char = re.search(r"(?<=k\()[^)]*(?=\))", task)
            char = str(match_char.group(0))
            #print(char)
            decoded_text += dictionary[word_id] + str(char)
        
            dictionary.append(dictionary[word_id] + char)
            print("\033[35m" + lines[i] + "\033[0m   \033[34m" + str(i+1) + " = " + dictionary[-1] +"\033[0m \033[33m"+  decoded_text + "\033[0m")
        else:
            task = lines[i]
            match_id = re.search(r'\(([^,]+),', task)
            word_id = int(match_id.group(1))
            #print(word_id)
            match_char = re.search(r"(?<=k\()[^)]*(?=\))", task)
            char = str(match_char.group(0))
            #print(char)
            decoded_text += dictionary[word_id] + str(char)
            print("\033[35m" + lines[i] + "\033[0m    "  +"\033[0m \033[33m"+  decoded_text + "\033[0m")
        i+= 1
    print(dictionary)
    return decoded_text
    

mode = input("Wybierz tryb. 1->kodownanie, 2->dekodowanie \n")
if(mode == "1"):
    with open("zakodowane.txt", "w", encoding="utf-8") as file:
        file.write(code())
elif(mode == "2"):
    with open("zdekodowane.txt", "w", encoding="utf-8") as file:
        file.write(decode())
else:
    print("Złe polecenie")
    