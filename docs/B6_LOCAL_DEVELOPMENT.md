# ILIACode B6 · Guide de développement local (natif + monitoring Docker)

Architecture quotidienne recommandée :
- **Mac (natif avec hot reload)** : FastAPI (`http://127.0.0.1:8000`) et Next.js (`http://127.0.0.1:3000`).
- **Docker Desktop (monitoring uniquement)** : Prometheus (`http://127.0.0.1:9090`) et Grafana (`http://127.0.0.1:3001`).
- **Optionnel (externe)** : serveur vLLM sur Google Colab L4 pour le mode `sovereign`.

Aucun conteneur backend ni frontend n'est lancé pendant le développement.

---

## 1. Démarrer Docker Desktop
Ouvrez **Docker Desktop** depuis Applications et attendez que son statut affiche **Running**.
Vérification :
```sh
docker info
```

## 2. Activer l'environnement Python
```sh
cd /Users/ayoubameur/Desktop/ILIAcode
source brique6_platform/backend/.venv/bin/activate
```

## 3. Lancer FastAPI en natif (hot reload `--reload`)
```sh
make dev-backend-mock
```
Ou selon le mode souhaité (sans reconstruire d'image Docker) :
```sh
make dev-backend
make dev-backend-sovereign
```
Le backend écoute uniquement sur `http://127.0.0.1:8000` (Swagger : `/docs`, readiness : `/api/ready`, métriques : `/metrics`).

## 4. Lancer Next.js en natif (autre terminal)
```sh
make dev-frontend
```
Ouvrez `http://127.0.0.1:3000`.

## 5. Lancer uniquement Prometheus & Grafana (Docker)
```sh
make monitoring-up
```
- **Prometheus** : `http://127.0.0.1:9090` (scrape uniquement `host.docker.internal:8000/metrics` toutes les 5s via [ops/prometheus/local.yml](file:///Users/ayoubameur/Desktop/ILIAcode/ops/prometheus/local.yml))
- **Grafana** : `http://127.0.0.1:3001` (`admin` / `iliacode-local`)

## 6. Vérifier les cibles Prometheus et Grafana
```sh
make monitoring-check
```
Vous devez voir `host.docker.internal:8000 up`.

Les redémarrages de FastAPI (ou le rechargement `--reload`) ne nécessitent **jamais** de redémarrer Prometheus ou Grafana.

## 7. Basculer entre les modes (`mock`, `api_demo`, `sovereign`)
Arrêtez `uvicorn` (`Ctrl+C`) puis relancez :
- Mock : `make dev-backend-mock`
- Souverain : `make dev-backend-sovereign`
- Démo API : configurez `brique6_platform/backend/.env` (`AI_MODE=api_demo`, `B6_EXTERNAL_AUTHORIZED=1`, `B6_API_KEY=...`) puis `make dev-backend`

## 8. Exécuter les tests Playwright API et k6
```sh
make demo-api-tests
make dev-normal
make dev-invalid
make dev-rate-limit
make dev-trace REQUEST_ID=<uuid>
```
> **Sécurité :** ne lancez jamais les tests de stress/charge `k6` contre Google Colab ou une API externe payante.

## 9. Arrêter le monitoring
```sh
make monitoring-down
```
Les volumes nommés (`b6_prometheus_data`, `b6_grafana_data`) conservent vos données.

## 10. Dépannage rapide
- **Port 8000 ou 3000 déjà occupé** : `make dev-backend*` et `make dev-frontend` affichent le processus qui occupe le port sans le tuer.
- **Port 9090 ou 3001 déjà occupé** (ex. ancien `ops/docker-compose.yml` actif) :
  ```sh
  docker compose -f ops/docker-compose.yml --profile monitoring down
  make monitoring-up
  ```
- **Cible Prometheus `down`** : vérifiez que FastAPI est bien démarré sur `127.0.0.1:8000` et répond à `curl http://127.0.0.1:8000/metrics`.
