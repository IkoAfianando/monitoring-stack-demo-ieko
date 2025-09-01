# Monitoring Stack Demo

This project demonstrates a complete monitoring stack using Prometheus, Grafana, Alertmanager, and a sample Python application.

## Components

- **Prometheus**: Collects and stores metrics from various sources.
- **Grafana**: Visualizes metrics in dashboards.
- **Alertmanager**: Handles alerts and sends notifications.
- **Node Exporter**: Exposes system metrics (CPU, RAM, Disk).
- **Sample App**: A Python application that generates custom metrics.

## Prerequisites

- Docker and Docker Compose installed on your system.

## How to Run

1. Clone or navigate to the project directory.
2. Run the following command to start all services:

   ```bash
   docker compose up -d
   ```

3. Access the services:
   - Prometheus: http://localhost:9090
   - Grafana: http://localhost:3000 (default login: admin/admin)
   - Alertmanager: http://localhost:9093
   - Sample App Metrics: http://localhost:8000

## Configuration

- **Prometheus**: Configured in `prometheus/prometheus.yml` with scrape targets and alert rules.
- **Alertmanager**: Configured in `alertmanager/config.yml` to send alerts to a webhook (update the URL for production).
- **Grafana**: Datasources and dashboards are provisioned automatically.

## Stopping the Services

To stop all services:

```bash
docker compose down
```

## Enhancements Made

- Removed obsolete `version` field from `docker-compose.yml`.
- Pinned `prometheus-client` version in `requirements.txt` for reproducibility.
- Added an additional alert rule for high CPU usage in `prometheus/alert.rules.yml`.

## Notes

- The Alertmanager is configured to send alerts to a webhook.site URL. Replace with your actual webhook URL for notifications.
- The sample app generates random metrics every 2 seconds for demonstration purposes.
