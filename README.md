# To-Do List — Clean Architecture com Flask

Aplicação web de lista de tarefas desenvolvida para o **Trabalho 2 de
Engenharia de Software**, aplicando **Clean Architecture**, os
**princípios SOLID** e **testes unitários** com `pytest`.

---

## Como executar

```bash
# 1. Criar e ativar ambiente virtual (opcional, recomendado)
python -m venv venv
source venv/bin/activate        # Linux/macOS
# venv\Scripts\activate         # Windows

# 2. Instalar dependências
pip install -r requirements.txt

# 3. Rodar a aplicação
python run.py
# Acesse http://127.0.0.1:5000

# 4. Rodar os testes
pytest
```

---

## Entidades (2)

| Entidade   | Responsabilidade                                        |
|------------|---------------------------------------------------------|
| `TaskList` | Agrupa tarefas por contexto. Valida nome, renomeia.     |
| `Task`     | Unidade de trabalho. Valida título, controla status, calcula atraso. |

Value objects: `Status` (pending / in_progress / done) e `Priority`
(low / medium / high).

## Histórias de usuário implementadas (6)

1. Como usuário, quero **criar uma lista** para organizar minhas tarefas
   por contexto.
2. Como usuário, quero **adicionar uma tarefa** a uma lista.
3. Como usuário, quero **marcar uma tarefa como concluída** para
   acompanhar meu progresso.
4. Como usuário, quero **ver as tarefas de uma lista filtrando por
   status** (todas / pendentes / concluídas).
5. Como usuário, quero **editar** o título, descrição, prioridade ou
   prazo de uma tarefa.
6. Como usuário, quero **excluir** tarefas e listas (com remoção em
   cascata das tarefas).

## Casos de uso (8)

`CreateTaskList`, `ListTaskLists`, `DeleteTaskList`, `CreateTask`,
`ListTasks`, `CompleteTask`, `UpdateTask`, `DeleteTask`.

---

## Clean Architecture

A dependência sempre aponta **para dentro**: camadas externas conhecem
as internas, nunca o contrário.

```
┌─────────────────────────────────────────────┐
│  Frameworks & Drivers   (Flask, SQLite)      │   app/, infra/
│  ┌───────────────────────────────────────┐  │
│  │  Interface Adapters  (rotas, repos,    │  │   app/routes/,
│  │   serializers, ports)                  │  │   infra/repositories/
│  │  ┌─────────────────────────────────┐  │  │
│  │  │  Use Cases  (regras de aplicação)│  │  │   use_cases/
│  │  │  ┌───────────────────────────┐  │  │  │
│  │  │  │  Entities  (regras de      │  │  │  │   domain/
│  │  │  │   negócio puras)           │  │  │  │
│  │  │  └───────────────────────────┘  │  │  │
│  │  └─────────────────────────────────┘  │  │
│  └───────────────────────────────────────┘  │
└─────────────────────────────────────────────┘
```

| Camada               | Pasta                  | Conhece Flask/SQLite? |
|----------------------|------------------------|-----------------------|
| Entities             | `domain/`              | Não                   |
| Use Cases            | `use_cases/`           | Não                   |
| Interface Adapters   | `app/routes/`, `infra/repositories/` | Sim     |
| Frameworks & Drivers | `app/main.py`, `infra/db/` | Sim               |

O `domain/` e o `use_cases/` **não importam** `flask` nem `sqlite3`. As
interfaces de repositório (`use_cases/ports/`) ficam na camada de
aplicação e são implementadas pela infraestrutura — é isso que inverte
a dependência.

### Estrutura de pastas

```
todo_app/
├── app/                          # Frameworks & Drivers + Interface
│   ├── main.py                   #   composition root (injeção de dep.)
│   ├── serializers.py            #   presenters entidade -> JSON
│   ├── routes/                   #   controllers HTTP
│   │   ├── task_list_routes.py
│   │   └── task_routes.py
│   └── templates/index.html      #   front-end (HTML + JS)
│
├── domain/                       # Entities (núcleo)
│   ├── entities/{task,task_list}.py
│   └── value_objects/{status,priority}.py
│
├── use_cases/                    # Use Cases + Ports
│   ├── ports/                    #   interfaces dos repositórios
│   ├── task/                     #   create, list, complete, update, delete
│   └── task_list/                #   create, list, delete
│
├── infra/                        # Implementações concretas
│   ├── db/database.py            #   conexão e schema SQLite
│   └── repositories/             #   SQLite + in-memory (testes)
│
├── tests/                        # Pytest
│   ├── domain/                   #   testes das entidades
│   └── use_cases/                #   testes dos casos de uso
│
├── requirements.txt
├── pytest.ini
└── run.py
```

---

## Princípios SOLID

| Princípio | Onde aparece |
|-----------|--------------|
| **S** — Single Responsibility | Cada use case tem uma única razão para mudar (uma operação). As entidades cuidam só de regra de negócio; os repositórios, só de persistência; os serializers, só de formatação. |
| **O** — Open/Closed | Adicionar uma nova forma de persistência (ex.: PostgreSQL) é criar uma classe que implementa o port, sem alterar use cases. O `in_memory_repositories.py` é exatamente isso. |
| **L** — Liskov Substitution | `SqliteTaskRepository` e `InMemoryTaskRepository` são intercambiáveis: os testes rodam os mesmos use cases com a versão em memória sem nenhuma adaptação. |
| **I** — Interface Segregation | `TaskRepository` e `TaskListRepository` são interfaces separadas. Nenhum cliente depende de métodos que não usa. |
| **D** — Dependency Inversion | Use cases dependem das abstrações em `use_cases/ports/`, não das classes SQLite. A injeção das implementações concretas ocorre só no `app/main.py`. |

---

## Testes

Os testes dos use cases usam **repositórios em memória**, isolando a
lógica de negócio da infraestrutura — não há banco real envolvido.

```bash
pytest -v
```

Cobertura: 26 testes (entidades + todos os casos de uso, incluindo
caminhos de erro como lista inexistente, título vazio e conclusão
duplicada).

## API REST

| Método | Rota                              | Ação                       |
|--------|-----------------------------------|----------------------------|
| GET    | `/api/lists`                      | Lista todas as listas      |
| POST   | `/api/lists`                      | Cria lista                 |
| DELETE | `/api/lists/<id>`                 | Exclui lista (cascata)     |
| GET    | `/api/lists/<id>/tasks?status=`   | Lista tarefas (com filtro) |
| POST   | `/api/lists/<id>/tasks`           | Cria tarefa                |
| PATCH  | `/api/tasks/<id>`                 | Edita tarefa               |
| PATCH  | `/api/tasks/<id>/complete`        | Conclui tarefa             |
| DELETE | `/api/tasks/<id>`                 | Exclui tarefa              |
