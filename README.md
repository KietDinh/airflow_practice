# Weather Data Project

## Setup and Permissions

If you encounter permission issues with Docker volumes (specifically for Airflow and Postgres), run the following commands from the project root. These adjust ownership and permissions so both the current user and the container services can read/write successfully.

### Airflow & DAGs

```bash
# Set group ownership to current user for the airflow directory
sudo chgrp -R $USER ./airflow

# Grant full read/write/execute permissions to owner and group (770)
sudo chmod -R 770 ./airflow

# Set the current user as owner of the dags folder for editing capabilities
sudo chown -R $USER:$USER ./airflow/dags
```

### Postgres Data

```bash
# Set group ownership to current user for the postgres directory
sudo chgrp -R $USER ./postgres

# Grant full read/write/execute permissions to owner and group
sudo chmod -R 770 ./postgres
```

## Database Access

To connect directly to the running PostgreSQL database inside the Docker container:

```bash
docker-compose exec <service_name> psql -U <db_user> -d <db_name>
```

Example based on current configuration:

```bash
# Connect to the 'db' service as 'db_user' to database 'db'
docker-compose exec db psql -U db_user -d db
```
