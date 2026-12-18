#!/bin/bash

echo "Comprobando estado de ServiceDesk..."

curl -k -i https://localhost/api/health

echo
