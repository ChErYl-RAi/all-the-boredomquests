import os
import sys
import glob

def resource_path():
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return base_path +"/"

folder=resource_path()

f=glob.glob(folder+"*.cherry", recursive=False)[0]
ftc=open(f, encoding="utf8")
f=ftc.read()
ftc.close()

code=f.splitlines()

instructions=[]
params=[]
data=[]
inputs=[]

for i in range(len(code)):
    if not code[i].endswith(":"):
        instructions.append(code[i].split("{")[0])
        params.append(code[i].split("{")[1])



places=[]
for q in range(len(instructions)):
    places.append("")

for w in range(len(instructions)):
    if instructions[w] == "place":
        places[w]=params[w]

i=0
j=0

while i<len(instructions)-1:
    i=j
    j+=1
    if instructions[i] == "show":
        print(params[i])
    if instructions[i] == "data":
        data.append(int(params[i]))
    if instructions[i] == "dtsw":
        print(data[int(params[i])])
    if instructions[i] == "sum":
        data[int(params[i].split("=")[0])] += int(params[i].split("=")[1])
    if instructions[i] == "sumdtd":
        data[int(params[i].split("=")[0])] += data[int(params[i].split("=")[1])]
    if instructions[i] == "input":
        inputs.append(input(params[i]))
    if instructions[i] == "nsshow":
        print(params[i], end="")
    if instructions[i] == "nsimpshow":
        print(inputs[int(params[i])], end="")
    if instructions[i] == "impshow":
        print(inputs[int(params[i])])
    if instructions[i] == "replinput":
        inputs[int(params[i].split("=")[0])]=input(params[i].split("=")[1])
    if instructions[i] == "addinput":
        inputs[int(params[i].split("=")[0])]+=input(params[i].split("=")[1])
    if instructions[i] == "sumttt":
        inputs[int(params[i].split("=")[0])]+=inputs[int(params[i].split("=")[1])]
    if instructions[i] == "texdat":
        inputs.append(params[i])
    if instructions[i] == "jump":
        j=places.index(params[i])
    if instructions[i] == "when":
        if params[i].split("&")[0] == params[i].split("&")[1].split("=")[0]:
            j+=int(params[i].split("&")[1].split("=")[1])
    if instructions[i] == "vwhen":
        if data[int(params[i].split("&")[0])] == int(params[i].split("&")[1].split("=")[0]):
            j+=int(params[i].split("&")[1].split("=")[1])
    if instructions[i] == "swhen":
        if inputs[int(params[i].split("&")[0])] == params[i].split("&")[1].split("=")[0]:
            j+=int(params[i].split("&")[1].split("=")[1])
        
