## Como rodar

Pré-requisito: Docker e Docker Compose instalados.

```bash
docker compose up -d --build
```


## URLs

| Serviço | URL | Login |
| --- | --- | --- |
| Aplicação | http://localhost:8000 | — |
| Prometheus | http://localhost:9090 | — |
| Grafana | http://localhost:3000 | admin / admin |
| Métricas da app | http://localhost:8000/metrics | — |
| Node Exporter | http://localhost:9100/metrics | — |

Recursos de exemplo já cadastrados: Sala 01, Sala 02 e Laboratório 01.