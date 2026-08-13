# 📊 Investor Insight

API inteligente para acompanhamento e análise de investimentos pessoais.

![Python](https://img.shields.io/badge/Python-3.13+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.116+-green?logo=fastapi)
![SQLite](https://img.shields.io/badge/SQLite-3-lightgrey?logo=sqlite)
![Status](https://img.shields.io/badge/status-v0.1-orange)

---

## 🚀 Visão Geral

O **Investor Insight** é um sistema desenvolvido para **acompanhar diariamente uma carteira de investimentos**, fornecendo:

- 📈 Cotações em tempo real
- 💰 Patrimônio consolidado
- 📊 Alocação percentual
- 🤖 Insights automáticos
- 🎯 Controle de metas
- 📅 Histórico patrimonial
- 📄 Relatórios e exportação CSV
- 🧠 Simulação inteligente de aportes

O objetivo é evoluir o projeto para um **SaaS completo com Next.js + TypeScript no frontend e Python/FastAPI no backend**.

---

# 🏗️ Arquitetura

```text
Cliente / Frontend
        │
        ▼
     FastAPI
        │
        ▼
      Core
        │
        ▼
    Services
        │
        ▼
   SQLite / BRAPI
```

---

# 📂 Estrutura do Projeto

```text
backend/
│
├── app/
│   ├── api/
│   ├── core/
│   ├── services/
│   ├── schemas/
│   ├── database/
│   ├── config/
│   └── main.py
│
├── data/
│   └── investor_insight.db
│
├── exports/
│   └── carteira.csv
│
├── tests/
├── requirements.txt
└── README.md
```

---

# ⚙️ Tecnologias

## Backend

- Python 3.13+
- FastAPI
- Uvicorn
- SQLite
- Requests
- Pydantic
- Pytest

## API de Mercado

- **BRAPI** → cotações da B3 em tempo real

---

# ▶️ Como Executar

## 1. Clonar o repositório

```bash
git clone https://github.com/OeGiaretta/Investor-Insight.git
cd Investor-Insight/backend
```

## 2. Criar ambiente virtual

### Windows (PowerShell)

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 3. Instalar dependências

```powershell
pip install -r requirements.txt
```

## 4. Iniciar a API

```powershell
uvicorn app.main:app --reload
```

Acesse:

- **API:** http://127.0.0.1:8000
- **Swagger:** http://127.0.0.1:8000/docs

---

# 📡 Endpoints Implementados

## Carteira

| Método | Endpoint | Descrição |
|--------|----------|------------|
| GET | `/api/carteira` | Carteira configurada |
| GET | `/api/carteira/resumo` | Patrimônio e posições |
| GET | `/api/carteira/alocacao` | Percentual de cada ativo |
| GET | `/api/carteira/insights` | Maior alta, queda e posição |
| GET | `/api/carteira/rebalanceamento` | Sugestão de rebalanceamento |
| GET | `/api/carteira/metas` | Progresso da meta patrimonial |
| POST | `/api/carteira/historico` | Salvar snapshot do patrimônio |
| GET | `/api/carteira/historico` | Consultar histórico salvo |
| GET | `/api/carteira/evolucao` | Evolução patrimonial |

---

## Mercado

| Método | Endpoint | Descrição |
|--------|----------|------------|
| GET | `/api/mercado/{ticker}` | Cotação em tempo real |

Exemplo:

```http
GET /api/mercado/PETR4
```

---

## Dashboard

| Método | Endpoint | Descrição |
|--------|----------|------------|
| GET | `/api/dashboard` | Dados completos do dashboard |
| GET | `/api/dashboard/executivo` | Visão executiva consolidada |

---

## Relatórios

| Método | Endpoint | Descrição |
|--------|----------|------------|
| GET | `/api/relatorios/diario` | Resumo diário da carteira |

---

## Exportação

| Método | Endpoint | Descrição |
|--------|----------|------------|
| GET | `/api/exportar/carteira` | Exportar carteira em CSV |

---

## Simulador

| Método | Endpoint | Descrição |
|--------|----------|------------|
| POST | `/api/simulador/aporte` | Sugestão inteligente de aporte |

Exemplo:

```json
{
  "valor": 200
}
```

---

# 🧪 Testes

Executar todos os testes:

```powershell
pytest
```

Os testes atuais cobrem:

- resumo da carteira
- insights
- alocação
- simulador de aporte

---

# 📊 Funcionalidades da v0.1

## ✅ Implementado

- [x] FastAPI configurado
- [x] Integração com BRAPI
- [x] Patrimônio em tempo real
- [x] Insights automáticos
- [x] Alocação percentual
- [x] Histórico em SQLite
- [x] Evolução patrimonial
- [x] Dashboard consolidado
- [x] Rebalanceamento automático
- [x] Metas patrimoniais
- [x] Relatório diário
- [x] Exportação CSV
- [x] Simulação inteligente de aportes
- [x] Schemas Pydantic
- [x] Testes automatizados

---

# 🛣️ Roadmap

## v0.2

- [ ] PostgreSQL
- [ ] CORS para Next.js
- [ ] Autenticação JWT
- [ ] Multiusuário
- [ ] Docker

## v0.3

- [ ] Frontend Next.js + TypeScript
- [ ] Dashboard com gráficos interativos
- [ ] Login e cadastro
- [ ] Temas claro/escuro

## v1.0

- [ ] SaaS em nuvem
- [ ] Aplicativo mobile
- [ ] Notificações automáticas
- [ ] Assistente de IA para investimentos
- [ ] Comparação com IBOV e S&P 500

---

# 📌 Exemplo de Resposta

```json
{
  "patrimonio": 3012.18,
  "total_ativos": 8,
  "maior_alta": "MGLU3",
  "maior_queda": "PETR4",
  "maior_posicao": "IVVB11",
  "progresso_meta": 3.01,
  "sugestao_aporte": "MGLU3"
}
```

---

# 👨‍💻 Autor

**Eduh Giaretta**

- GitHub: https://github.com/OeGiaretta

---

# ⭐ Status do Projeto

> **Investor Insight v0.1** — Backend funcional para acompanhamento inteligente de investimentos pessoais, pronto para integração futura com **Next.js + TypeScript**. 🚀