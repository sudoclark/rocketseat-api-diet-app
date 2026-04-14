# API para app de dieta (Rocketseat)
Essa API feita com Flask foi desenvolvida como projeto final do módulo 2 do curso de Python da Rocketseat.

## Objetivo
Criar uma API funcional com um CRUD básico, onde o usuário pode cadastrar suas refeições diárias para acompanhamento de sua dieta. 

## Sobre a aplicação
### Modelagem de Dados
Para modelagem eu criei uma classe chamada 'Meal', onde o usuário pode cadstrar:
-  ```user``` - Nome do usuário.
-  ```meal_name``` - Nome da refeição.
-  ```description``` - Descrição da refeição, caso ele queira inserir maiores detalhes.
-  ```date_time``` - Data e hora daquela refeição.
-  ```is_on_diet``` - Booleano representando se a refeição está dentro da dieta ou não.

### Rotas da API
-  ```POST /meals``` - Criação da refeição. O usuário precisa enviar todos os campos, a única informação opcional é a descrição.
-  ```GET /meals/username``` - Listagem de todas as refeições de um usuário em específico.
-  ```GET /meals/id``` - Lista uma refeição em específico.
-  ```PUT /meals/id``` - O usuário consegue editar os dados de uma refeição. É necessário que ele envie todos os dados no body, mesmo que só queira alterar um campo.
-  ```DELETE /meals/id``` - Rota para deleção de uma refeição.

### Como rodar
1. Assim que fizer o clone do projeto na sua máquina, crie o seu ambiente virtual e o ative
```
python3 -m venv venv
source venv/bin/activate
```

2. Instale as dependências que constam no arquivo ```requirements.txt```.  
```
pip3 install -r requirements.txt
```

3. Em seguida, crie o Banco de Dados na sua máquina.
```
flask shell
db.create_all()
db.session.commit()
```

4. Por fim, inicie a aplicação
```
python3 app.py
```

## Considerações finais
- Eu optei por usar ```SQLite``` nesse projeto para manter tudo o mais simplificado possível. Como é só para testes/estudos, ele supre bem a necessidade.
- Ainda pensando na simplicidade, eu resolvi criar um único Banco de Dados com todas as informações. Como as instruções não especificavam que o usuário precisaria se cadastrar/autenticar, eu fiz um único banco onde temos tanto a informação do usuário ao qual aquela refeição está vinculada, quanto os detalhes dessa refeição.