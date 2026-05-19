#Exercícios 1 e 2
"""
import csv

with open("aula.txt", "w")as arquivo:
    arquivo.write("Python é legal!\n")
    arquivo.write("Aprendendo manipulação de arquivos\n")

with open("aula.txt", "r") as arquivo:
    print(arquivo.read())
"""



#Exercícios 3 e 4
"""
import csv
with open("alunos.csv", "w", newline='') as f:
    writer = csv.writer(f, delimiter = ';')
    writer.writerow(["Nome", "Idade"])

    writer.writerow(["João", 20])
    writer.writerow(["Maria", 22])

with open("alunos.csv", "r") as f:
    reader = csv.reader(f)
    for row in reader:
        print(row)
"""



#Exercícios 5 e 6
"""
import json
with open("info.json", "w") as f:
    json.dump({"gato": "Felix", "Cachorro": "Rex"}, f)

with open("info.json", "r") as f:
    info = json.load(f)
    print(info)
"""




#Exercícios 7 e 8
xml_str = """<?xml version="1.0" encoding="UTF-8"?>
<elementos>
    <elemento>
        <nome>Hidrogênio</nome>
        <simbolo>H</simbolo>
        <numero_atomico>1</numero_atomico>
    </elemento>

    <elemento>
        <nome>Oxigênio</nome>
        <simbolo>O</simbolo>
        <numero_atomico>8</numero_atomico>
    </elemento>
</elementos>
"""

with open("elementos.xml", "w", encoding="utf-8") as f:
    f.write(xml_str)

with open("elementos.xml", "r", encoding="utf-8") as f:
    elementos = f.read()
    print(elementos)
