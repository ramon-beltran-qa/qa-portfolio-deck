# Performance Test with k6

## Step 1: Run k6 script
cd 03-performance && k6 run script.js
Si falla, reportar error y parar.

## Step 2: Check thresholds
Verificar que los thresholds de k6 pasaron (vueltas, tasa de error, tiempo de respuesta).

## Step 3: Report results
Reportar métricas: VUs, iterations, http_req_duration, checks.
