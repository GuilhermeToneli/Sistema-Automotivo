# Sistema-Automotivo

🚗 Sistema de Gestão de Estoque de Veículos
📌 Descrição

Este projeto tem como objetivo desenvolver um sistema de gestão de estoque de veículos para concessionárias e empresas do setor automotivo.
A aplicação permite o cadastro, atualização, remoção e consulta de veículos, além de oferecer funcionalidades de filtro por características específicas como modelo, ano, marca e preço.

O sistema foi desenvolvido para resolver problemas comuns enfrentados por concessionárias, como a falta de organização, dificuldade em acessar informações e ausência de integração tecnológica.

🎯 Funcionalidades

🔑 Login e autenticação de usuários (Administrador / Comum).

👨‍💼 Cadastro de usuários (somente Administrador).

🚙 Cadastro de veículos com campos obrigatórios.

✏️ Atualização de informações (entrada/saída de veículos).

❌ Remoção de veículos do estoque.

🔍 Consulta e filtro de veículos (por modelo, ano, marca e preço).

📊 Relatórios e organização do estoque.

🛠️ Tecnologias Utilizadas

Linguagem: Java (Spring Boot)

Banco de Dados: MySQL (relacional)

Front-End: HTML, CSS e JavaScript

Integração: API REST com Spring Boot

Controle de versão: Git e GitHub

📂 Estrutura do Projeto
/sistema-estoque-veiculos
│── /backend        # Código do back-end em Spring Boot
│── /frontend       # Código do front-end (HTML, CSS, JS)
│── /database       # Script SQL para criação do banco de dados
│── /docs           # Documentação (PDF, diagramas, fluxograma)
│── README.md       # Documentação principal do projeto


📊 Diagramas

✅ Fluxograma: Representa o fluxo principal da aplicação (Login → Cadastro → Atualização → Consulta → Filtro → Sair).

✅ Diagrama de Classes UML: Representa a modelagem de dados com entidades como Usuário, Veículo, Estoque.

👥 Perfis de Usuário

Administrador

Pode cadastrar novos usuários.

Acessa todas as funcionalidades do sistema.

Usuário Comum

Pode apenas consultar, cadastrar e atualizar veículos.

Não tem permissão para cadastrar novos usuários.

🔒 Segurança

Autenticação por login e senha.

Senhas armazenadas de forma segura (criptografia opcional).

Controle de sessão de usuário.

🚀 Como Executar o Projeto

Clone este repositório:
git clone https://github.com/seu-usuario/sistema-estoque-veiculos.git

Configure o banco de dados MySQL com o script em /database.

Inicie o back-end com o Spring Boot:
mvn spring-boot:run

Abra o front-end no navegador (pasta /frontend).

Faça login e utilize o sistema normalmente.

📖 Conceitos Aplicados

Programação Orientada a Objetos (POO): encapsulamento, herança e polimorfismo.

Estruturas de Dados e Algoritmos: manipulação de listas, filtros e buscas.

Banco de Dados Relacional: modelagem, consultas e persistência de dados.

👨‍🏫 Autoria

Projeto desenvolvido para fins acadêmicos por Guilherme Toneli Loronha – curso de Análise e Desenvolvimento de Sistemas (UNIFECAF).
