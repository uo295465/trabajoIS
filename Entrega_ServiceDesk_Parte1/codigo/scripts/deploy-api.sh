#!/bin/bash

set -e

echo "Desplegando ServiceDesk API..."

sudo cp api/app.py /opt/servicedesk/api/app.py

echo "Reiniciando servicio..."
sudo systemctl restart servicedesk-api

echo "Comprobando estado..."
sudo systemctl is-active servicedesk-api

echo "Despliegue completado."
