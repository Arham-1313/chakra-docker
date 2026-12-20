#!/bin/bash
# Creates a local editor login (a superuser who is a Chakra admin) once the local stack is up.
# Usage: ./scripts/local-admin.sh [username]

set -euo pipefail

cd "$(dirname "$0")/.."
USERNAME=${1:-admin}

if [ -n "${DJANGO_SUPERUSER_PASSWORD:-}" ]; then
    # Non-interactive, for scripts: DJANGO_SUPERUSER_PASSWORD=... ./scripts/local-admin.sh
    docker compose exec -T -e DJANGO_SUPERUSER_PASSWORD chakra-backend \
        python manage.py createsuperuser --noinput --username "$USERNAME" --email "$USERNAME@localhost"
else
    docker compose exec chakra-backend python manage.py createsuperuser --username "$USERNAME"
fi
docker compose exec -T chakra-backend python manage.py shell -c "
from chakra_auth.models import ChakraUser
ChakraUser.objects.filter(username='$USERNAME').update(is_chakra_admin=True, full_name='$USERNAME')
print('$USERNAME is a Chakra admin')
"

cat <<'EOF'

Log in at http://localhost:8000/admin/ with this username and password,
then open the editor at http://localhost:3000/
EOF
