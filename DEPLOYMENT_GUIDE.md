# Deployment Guide

This guide provides detailed instructions for deploying the Project Management API to production environments.

## Pre-Deployment Checklist

- [ ] All tests passing (`pytest tests/ -v`)
- [ ] Code review completed
- [ ] Dependencies updated and tested
- [ ] Security scanning completed
- [ ] Database backup strategy in place
- [ ] Monitoring and logging configured
- [ ] SSL/TLS certificates obtained
- [ ] Domain name configured

## Environment Setup

### 1. Generate Strong JWT Secret

```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Store this securely in your environment.

### 2. Production Environment Variables

Create `.env.production`:

```
# Database
DATABASE_URL=postgresql://db_user:strong_password@db_host:5432/prod_db

# JWT
JWT_SECRET_KEY=<generated-strong-secret>
JWT_ALGORITHM=HS256
JWT_EXPIRATION_HOURS=24

# API
API_TITLE=Project Management API
API_VERSION=1.0.0
DEBUG=false
```

### 3. PostgreSQL Setup

```sql
-- Create dedicated user
CREATE USER project_api_user WITH PASSWORD 'strong_password_here';

-- Create database
CREATE DATABASE project_management_prod OWNER project_api_user;

-- Grant privileges
GRANT ALL PRIVILEGES ON DATABASE project_management_prod TO project_api_user;
```

## Docker Deployment

### 1. Build Production Image

```bash
docker build -t project-api:1.0.0 .
docker tag project-api:1.0.0 project-api:latest
```

### 2. Push to Registry

```bash
docker tag project-api:latest your-registry/project-api:latest
docker push your-registry/project-api:latest
```

### 3. Run with Docker Compose (Production)

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  db:
    image: postgres:15-alpine
    container_name: project_management_db_prod
    environment:
      POSTGRES_USER: project_api_user
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
      POSTGRES_DB: project_management_prod
    volumes:
      - postgres_data_prod:/var/lib/postgresql/data
    restart: always
    networks:
      - project_network_prod
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U project_api_user"]
      interval: 10s
      timeout: 5s
      retries: 5

  api:
    image: your-registry/project-api:latest
    container_name: project_management_api_prod
    environment:
      DATABASE_URL: postgresql://project_api_user:${POSTGRES_PASSWORD}@db:5432/project_management_prod
      JWT_SECRET_KEY: ${JWT_SECRET_KEY}
      JWT_ALGORITHM: HS256
      JWT_EXPIRATION_HOURS: 24
      DEBUG: 'false'
    restart: always
    depends_on:
      db:
        condition: service_healthy
    networks:
      - project_network_prod
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 10s
      retries: 3

volumes:
  postgres_data_prod:

networks:
  project_network_prod:
    driver: bridge
```

Deploy:

```bash
docker-compose -f docker-compose.prod.yml up -d
```

## Nginx Reverse Proxy Configuration

Create `/etc/nginx/sites-available/project-api`:

```nginx
upstream api_backend {
    server localhost:8000;
}

server {
    listen 80;
    server_name api.yourdomain.com;
    
    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name api.yourdomain.com;
    
    # SSL Configuration
    ssl_certificate /etc/letsencrypt/live/api.yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/api.yourdomain.com/privkey.pem;
    ssl_protocols TLSv1.2 TLSv1.3;
    ssl_ciphers HIGH:!aNULL:!MD5;
    ssl_prefer_server_ciphers on;
    
    # Security Headers
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header X-XSS-Protection "1; mode=block" always;
    
    # Logging
    access_log /var/log/nginx/project-api-access.log;
    error_log /var/log/nginx/project-api-error.log;
    
    # Proxy settings
    location / {
        proxy_pass http://api_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }
}
```

Enable the site:

```bash
sudo ln -s /etc/nginx/sites-available/project-api /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

## SSL/TLS with Let's Encrypt

```bash
sudo apt-get install certbot python3-certbot-nginx
sudo certbot certonly --standalone -d api.yourdomain.com
```

## Database Backups

### Automated Daily Backups

Create `/opt/scripts/backup-db.sh`:

```bash
#!/bin/bash

BACKUP_DIR="/backups/postgres"
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_FILE="$BACKUP_DIR/project_db_$TIMESTAMP.sql.gz"

mkdir -p "$BACKUP_DIR"

# Docker backup
docker exec project_management_db_prod pg_dump \
  -U project_api_user \
  project_management_prod | gzip > "$BACKUP_FILE"

# Keep last 7 days
find "$BACKUP_DIR" -name "*.sql.gz" -mtime +7 -delete

echo "Backup completed: $BACKUP_FILE"
```

Add to crontab:

```bash
0 2 * * * /opt/scripts/backup-db.sh
```

## Monitoring and Logging

### Using ELK Stack

1. **Elasticsearch**: Store logs
2. **Logstash**: Process logs
3. **Kibana**: Visualize logs

Configure application logging in `main.py` to send logs to Elasticsearch.

### Using Prometheus and Grafana

Integrate Prometheus metrics for monitoring API performance.

## Scaling Considerations

### Horizontal Scaling

1. **Load Balancing**: Use Nginx or AWS ELB
2. **Multiple API Instances**: Run multiple API containers
3. **Database Replication**: PostgreSQL replication for read scaling
4. **Caching**: Redis for session/cache layer

Example scaled setup:

```yaml
services:
  # ... existing services ...
  
  api_1:
    image: your-registry/project-api:latest
    environment: *api-env
  
  api_2:
    image: your-registry/project-api:latest
    environment: *api-env
  
  api_3:
    image: your-registry/project-api:latest
    environment: *api-env

  # Load balancer (Nginx)
```

### Performance Optimization

1. **Database Indexing**: Already implemented on `owner_id` and `project_id`
2. **Connection Pooling**: SQLAlchemy pool configuration
3. **Caching**: Implement Redis for frequent queries
4. **Query Optimization**: Monitor slow queries

## Post-Deployment Verification

```bash
# Health check
curl https://api.yourdomain.com/health

# API documentation
https://api.yourdomain.com/docs

# Test authentication
curl -X POST https://api.yourdomain.com/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}'

# Monitor logs
docker logs -f project_management_api_prod
```

## Troubleshooting Production Issues

### API Not Responding

```bash
# Check container status
docker ps | grep project

# View logs
docker logs project_management_api_prod

# Restart container
docker restart project_management_api_prod
```

### Database Connection Issues

```bash
# Test database connection
docker exec project_management_db_prod psql -U project_api_user -d project_management_prod -c "SELECT 1"

# Check database size
docker exec project_management_db_prod psql -U project_api_user -d project_management_prod -c "SELECT pg_size_pretty(pg_database_size('project_management_prod'))"
```

### Performance Issues

1. Monitor query performance in PostgreSQL logs
2. Check API response times in Nginx logs
3. Profile Python code for bottlenecks
4. Implement caching if needed

## Rollback Procedure

```bash
# Stop current version
docker-compose -f docker-compose.prod.yml down

# Switch to previous version
docker tag project-api:v1.0.0 project-api:latest

# Restart with previous version
docker-compose -f docker-compose.prod.yml up -d

# Verify
curl https://api.yourdomain.com/health
```

## Security Hardening

1. Keep Docker images updated
2. Use secrets management (Vault, Secrets Manager)
3. Implement WAF (Web Application Firewall)
4. Regular security audits
5. Keep dependencies updated
6. Implement rate limiting
7. Use strong database passwords
8. Enable audit logging

## Support and Maintenance

- Monitor application logs regularly
- Schedule regular backups
- Update dependencies monthly
- Review and optimize queries
- Monitor resource usage
- Plan capacity upgrades
