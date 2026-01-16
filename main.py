# ==============================
# ETL - Funcionários 
# ==============================

import json

# ---------- EXTRACT ----------
employees = [
    {"id": 1, "name": "Ana Silva", "department": "Investimentos", "news": []},
    {"id": 2, "name": "Bruno Costa", "department": "Crédito", "news": []},
    {"id": 3, "name": "Carla Souza", "department": "Tecnologia", "news": []},
    {"id": 4, "name": "Daniel Pereira", "department": "Risco", "news": []},
    {"id": 5, "name": "Eduarda Lima", "department": "Compliance", "news": []},
    {"id": 6, "name": "Felipe Rocha", "department": "Marketing", "news": []},
    {"id": 7, "name": "Gabriela Martins", "department": "Operações", "news": []},
    {"id": 8, "name": "Henrique Alves", "department": "Produtos", "news": []},
    {"id": 9, "name": "Isabela Nunes", "department": "Analytics", "news": []},
    {"id": 10, "name": "João Ribeiro", "department": "Atendimento", "news": []},
]

# ---------- TRANSFORM ----------
def generate_message(employee):
    return (
        f"{employee['name']}, investir no seu crescimento financeiro "
        f"é tão importante quanto sua atuação em {employee['department']}."
    )

for employee in employees:
    message = generate_message(employee)
    employee["news"].append({
        "icon": "https://digitalinnovationone.github.io/santander-dev-week-2023-api/icons/credit.svg",
        "description": message
    })

# ---------- LOAD ----------
with open("employees_with_news.json", "w", encoding="utf-8") as file:
    json.dump(employees, file, ensure_ascii=False, indent=2)

print("ETL finalizado com sucesso!")
