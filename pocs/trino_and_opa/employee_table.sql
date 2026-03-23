create database employee;
use employee;

DROP TABLE if exists employee.dbo.pii_fake_test;

CREATE TABLE employee.dbo.pii_fake_test (
   nome varchar(250),
   "endereco" varchar(250),
   telefone varchar(100),
   "email" varchar(250),
   cpf varchar(100),
   rg varchar(100),
   "genero" varchar(100),
   "estado_civil" varchar(100)
);

-- Esses dados são fakes e foram gerados com Python.
INSERT INTO employee.dbo.pii_fake_test (nome,endereco,telefone,"email",cpf,rg,genero,"estado_civil") VALUES
	 ('Dra. Agatha Caldeira','Lago da Cunha
Barroca
09547305 Castro / ES','+55 51 8390 5195','duartelucas@example.org','72510698303','6568848','Feminino','Solteiro(a)'),
	 ('Daniel Correia','Morro de Fogaça
Colégio Batista
07825-985 Ribeiro da Serra / RJ','0900-307-4319','uduarte@example.net','75426980365','8901715','Feminino','Solteiro(a)'),
	 ('Luna Pinto','Vale Eloah Fogaça, 356
Pousada Santo Antonio
72193812 Farias do Norte / AP','(071) 7295 1443','hviana@example.com','92607435838','7227798','Feminino','Viúvo(a)'),
	 ('Ana Vitória da Mota','Trevo Lopes, 21
Vila Nova Paraíso
67235031 Melo das Flores / RO','0800-997-4022','marina12@example.com','80562193740','2209356','Feminino','Solteiro(a)'),
	 ('Dra. Mirella Gomes','Núcleo Mariane Pinto
Novo Tupi
77576129 da Cunha de Costa / RN','+55 (071) 8408-6268','mariane11@example.com','32601479507','9658850','Masculino','Casado(a)'),
	 ('Maria Julia Gomes','Estação Ana Sophia Martins, 36
São Geraldo
80646-565 Rocha / PE','+55 31 2132-2246','maria-sophia46@example.net','10936587466','8836526','Feminino','Solteiro(a)'),
	 ('Luna da Mota','Largo de Rodrigues, 19
São Tomaz
56376151 da Rocha de Cunha / TO','+55 (031) 4981-6263','freitaserick@example.net','68720415362','1685534','Feminino','Solteiro(a)'),
	 ('Raquel Novaes','Residencial Alexandre Porto, 39
Caiçaras
17361-896 Mendes / AC','(071) 6720-4443','qjesus@example.com','42093586738','6656943','Masculino','Solteiro(a)'),
	 ('Heloísa Alves','Campo de Peixoto, 94
Vila Havaí
51311-933 Viana / AC','(031) 6839 9946','luiz-fernandoviana@example.net','76948531237','1646081','Feminino','Divorciado(a)'),
	 ('Antônio Costela','Via Yago Fernandes, 95
Prado
72550-586 da Luz / PR','+55 (051) 7701 1583','davi-lucas38@example.com','19862407387','1199645','Masculino','Divorciado(a)'),
	 ('Sophia da Mata','Ladeira de da Costa, 82
Jatobá
80228-950 Gomes / RJ','(061) 5407 9421','csilveira@example.org','72910846369','8056706','Feminino','Casado(a)'),
	 ('Isis Gonçalves','Fazenda Letícia Rodrigues, 62
Vila Santa Rosa
12900020 Cavalcanti dos Dourados / MA','0500-118-2486','souzagustavo-henrique@example.net','78612495300','7659264','Masculino','Viúvo(a)'),
	 ('Joana Fogaça','Passarela da Mata, 78
Itaipu
96817678 Souza do Amparo / MS','+55 21 8492 2328','pda-mota@example.org','64512803998','2783499','Feminino','Casado(a)'),
	 ('Yuri Fogaça','Trecho da Rosa, 68
Vila Copacabana
77928-887 Moreira de Araújo / SP','11 0245 2467','da-rosavicente@example.org','41830956701','9210584','Masculino','Casado(a)'),
	 ('Isadora Barbosa','Aeroporto de Alves, 26
Dom Cabral
88785115 Duarte Paulista / RR','+55 41 6906-6632','joao-vitor84@example.org','53169874039','3207743','Masculino','Casado(a)'),
	 ('Stephany Melo','Colônia Daniela Vieira
Horto
44973769 Carvalho / PR','(071) 5465-4854','erocha@example.com','04395827179','1223201','Masculino','Divorciado(a)'),
	 ('Ana Beatriz Gomes','Vila Ana Clara Gomes, 37
Vila Paraíso
27202611 Porto / PA','81 3412-2361','amartins@example.org','68950432765','7929511','Masculino','Solteiro(a)'),
	 ('Matheus Gonçalves','Avenida Isadora Viana, 4
Heliopolis
84319710 Martins de Minas / ES','+55 21 5748-6365','santosalexandre@example.com','91586402315','5415901','Masculino','Viúvo(a)'),
	 ('Evelyn Cavalcanti','Residencial Araújo
Havaí
66087602 Alves das Flores / MA','+55 (041) 9950-9921','alexia28@example.com','92786413087','3614369','Masculino','Casado(a)'),
	 ('Heloísa da Costa','Largo Caldeira, 34
Marieta 3ª Seção
39718-265 da Paz / MT','(021) 1018-1568','maria-ceciliada-paz@example.net','36270584108','6338542','Masculino','Casado(a)');

SELECT * FROM employee.dbo.pii_fake_test;
