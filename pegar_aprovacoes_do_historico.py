def eh_ano(uma_string:str):
  return (uma_string.isnumeric()) and (len(uma_string) == 4) and (int(uma_string) > 2000)


def is_float(value):
  try:
    float(value)
    float(value[0])
    float(value[-1])
    return True
  except:
    return False


historico_em_texto = open("historico_usp.md", "r", encoding="utf-8")
aprovacoes = open("aprovacoes.txt", "w", encoding="utf-8")

semestres = {}
semestre_atual = ""

materia = ""
descricao = ""
status = ""
nota_final = ""

buffer_materia = []

for linha in historico_em_texto:
  frase = linha.replace("\n", "").split(" ")
  buffer_materia += frase

  if(len(frase) > 1):
    if(eh_ano(frase[0])):
      semestre_atual = f"{frase[0]}_{frase[2][0]}"
      buffer_materia = []

    else:
      nota_final = buffer_materia[-2]
      

      if(is_float(nota_final)):

        materia = buffer_materia[0]
        status = buffer_materia[-1]

        index = 1
        while not buffer_materia[index].isnumeric():
          index += 1

        descricao = " ".join(buffer_materia[1:index]).replace("(", "").replace(")", "")

        if(status == "A"):
          print(f"{semestre_atual} - {materia} - \"{descricao}\" - {status} - {nota_final}")
          aprovacoes.write(f"{semestre_atual} - {materia} - \"{descricao}\" - {status} - {nota_final}\n")

        buffer_materia = []

    
aprovacoes.close()

historico_em_texto.close()