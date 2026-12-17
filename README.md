# Chai Stall
Flask and PostgreSQL ordering demo. Create a local .env with DB_PASSWORD set to a unique random value. Run docker compose up -d --build --wait and visit http://localhost:8093. Orders and menu items persist in the orders volume. Keep .env private.

## Release 1.0.0
The Cardamom Chai feature adds a fourth menu item at INR 30. Two cups cost INR 60.
Docker Hub image: bhavyadhanuka26/chai-stall:1.0.0
CI installs dependencies, builds the image and tests a real order against PostgreSQL on every push.
